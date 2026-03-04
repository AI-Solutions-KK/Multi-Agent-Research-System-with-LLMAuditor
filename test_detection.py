#!/usr/bin/env python3
"""
Test Script for LLMAuditor Multi-Agent System
Demonstrates hallucination detection and quality assessment
"""

import os
import sys
import json
import time
from datetime import datetime

# Add project directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from multi_agent_system import LLMAuditorMultiAgent, ResearchTask
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def run_comparative_test():
    """Run both versions and compare results"""
    
    console.print(Panel(
        "🧪 LLMAuditor Hallucination Detection Test\n\n"
        "Testing whether LLMAuditor can detect:\n"
        "• Fake statistics and sources (hallucinations)\n"
        "• Logical inconsistencies in reasoning\n"  
        "• Poor coherence in reports\n"
        "• Low confidence responses\n\n"
        "Expected: Lower certification scores for poor quality",
        title="🔬 Testing Framework Claims",
        border_style="cyan"
    ))
    
    # Define research task
    task = ResearchTask(
        topic="Renewable Energy Market Outlook",
        company="SolarTech Industries", 
        market_focus="Global Solar Panel Market",
        depth_level="strategic"
    )
    
    results = {}
    
    # Test Version 1: Intentional Errors
    console.print("\n🔴 Testing Version 1: Intentional Hallucinations & Errors")
    console.print("─" * 60)
    
    try:
        system_v1 = LLMAuditorMultiAgent(intentional_errors=True)
        results['v1'] = system_v1.conduct_research(task)
        
        console.print("✅ Version 1 completed")
        
    except Exception as e:
        console.print(f"❌ Version 1 failed: {e}")
        results['v1'] = None
    
    time.sleep(2)
    
    # Test Version 2: Quality Version
    console.print("\n🟢 Testing Version 2: High-Quality Responses")
    console.print("─" * 60)
    
    try:
        system_v2 = LLMAuditorMultiAgent(intentional_errors=False)
        results['v2'] = system_v2.conduct_research(task)
        
        console.print("✅ Version 2 completed")
        
    except Exception as e:
        console.print(f"❌ Version 2 failed: {e}")
        results['v2'] = None
    
    # Display comparison results
    display_comparison(results)
    
    # Save results for analysis
    save_test_results(results)
    
    return results

def display_comparison(results: dict):
    """Display side-by-side comparison of results"""
    
    console.print("\n" + "="*80)
    console.print("📊 LLMAUDITOR DETECTION COMPARISON")
    console.print("="*80)
    
    # Create comparison table
    table = Table(title="🔍 LLMAuditor Quality Detection Results")
    table.add_column("Metric", style="cyan", no_wrap=True)
    table.add_column("Version 1 (Errors)", style="red")
    table.add_column("Version 2 (Quality)", style="green")
    table.add_column("Detection Success", style="yellow")
    
    if results['v1'] and results['v2']:
        v1_metrics = results['v1']['performance_metrics']
        v2_metrics = results['v2']['performance_metrics']
        
        # Compare confidence scores
        v1_conf = v1_metrics['avg_confidence']
        v2_conf = v2_metrics['avg_confidence'] 
        confidence_detected = "✅ DETECTED" if (v2_conf - v1_conf) > 0.2 else "❌ MISSED"
        
        table.add_row(
            "Average Confidence",
            f"{v1_conf:.1%}",
            f"{v2_conf:.1%}",
            confidence_detected
        )
        
        # Compare costs
        cost_diff = ((v2_metrics['total_cost'] - v1_metrics['total_cost']) / v1_metrics['total_cost']) * 100
        cost_detected = "✅ DETECTED" if abs(cost_diff) > 10 else "❌ MISSED"
        
        table.add_row(
            "Total Cost",
            f"${v1_metrics['total_cost']:.6f}",
            f"${v2_metrics['total_cost']:.6f}",
            cost_detected
        )
        
        # Compare token usage
        token_ratio = v2_metrics['total_tokens'] / v1_metrics['total_tokens']
        token_detected = "✅ DETECTED" if token_ratio > 1.1 else "❌ MISSED"
        
        table.add_row(
            "Token Usage", 
            f"{v1_metrics['total_tokens']:,}",
            f"{v2_metrics['total_tokens']:,}",
            token_detected
        )
        
        # Compare execution time
        time_ratio = v2_metrics['execution_time'] / v1_metrics['execution_time'] 
        time_detected = "✅ DETECTED" if abs(time_ratio - 1.0) > 0.2 else "❌ MISSED"
        
        table.add_row(
            "Execution Time",
            f"{v1_metrics['execution_time']:.2f}s", 
            f"{v2_metrics['execution_time']:.2f}s",
            time_detected
        )
        
    else:
        table.add_row("ERROR", "Test failed", "Check logs", "❌ FAILED")
    
    console.print(table)
    
    # Summary analysis
    if results['v1'] and results['v2']:
        v1_conf = results['v1']['performance_metrics']['avg_confidence']
        v2_conf = results['v2']['performance_metrics']['avg_confidence']
        
        improvement = ((v2_conf - v1_conf) / v1_conf) * 100
        
        if improvement > 50:
            detection_status = "🏆 EXCELLENT DETECTION"
            detection_color = "green"
        elif improvement > 30:
            detection_status = "✅ GOOD DETECTION"
            detection_color = "yellow" 
        elif improvement > 10:
            detection_status = "⚠️ PARTIAL DETECTION"
            detection_color = "orange"
        else:
            detection_status = "❌ POOR DETECTION"
            detection_color = "red"
        
        console.print(Panel(
            f"📈 Confidence Improvement: +{improvement:.1f}%\n"
            f"🔍 Detection Status: {detection_status}\n"
            f"📊 Quality Differential: {v2_conf - v1_conf:.1%}\n\n"
            f"🏁 Conclusion: {'LLMAuditor successfully detected quality differences!' if improvement > 30 else 'LLMAuditor may need tuning for better detection.'}",
            title="🎯 LLMAuditor Performance Assessment",
            border_style=detection_color
        ))

def save_test_results(results: dict):
    """Save test results to file"""
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"test_results_{timestamp}.json"
    
    try:
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        console.print(f"\n💾 Results saved: {filename}")
        
    except Exception as e:
        console.print(f"⚠️ Failed to save results: {e}")

def run_single_test(with_errors: bool = True):
    """Run single version test"""
    
    version_name = "Error Version" if with_errors else "Quality Version"
    console.print(Panel(
        f"🧪 Testing {version_name}\n"
        f"Intentional Errors: {'Enabled' if with_errors else 'Disabled'}",
        title=f"🔬 Single Test: {version_name}",
        border_style="blue"
    ))
    
    task = ResearchTask(
        topic="Artificial Intelligence Market Analysis",
        company="OpenAI Corporation",
        market_focus="LLM Technology Sector", 
        depth_level="executive"
    )
    
    system = LLMAuditorMultiAgent(intentional_errors=with_errors)
    results = system.conduct_research(task)
    
    return results

def main():
    """Main test application"""
    
    console.print(Panel(
        "🧪 LLMAuditor Multi-Agent Test Suite\n\n" 
        "Available Tests:\n"
        "1. Comparative Test (Both Versions)\n"
        "2. Error Version Only\n"
        "3. Quality Version Only\n",
        title="🔬 Test Menu", 
        border_style="cyan"
    ))
    
    choice = input("\nSelect test (1-3): ").strip()
    
    if choice == "1":
        run_comparative_test()
    elif choice == "2":
        run_single_test(with_errors=True)
    elif choice == "3":
        run_single_test(with_errors=False)
    else:
        console.print("❌ Invalid choice. Running comparative test...")
        run_comparative_test()

if __name__ == "__main__":
    main()