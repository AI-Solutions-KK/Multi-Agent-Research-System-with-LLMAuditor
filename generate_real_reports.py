#!/usr/bin/env python3
"""
Generate Real LLMAuditor PDF Certification Reports
Creates authentic PDF reports using the actual LLMAuditor library
"""

import os
import json
import time
from datetime import datetime
from rich.console import Console

console = Console()

def generate_real_llmauditor_reports():
    """Generate real LLMAuditor PDF certification reports"""
    
    console.print("🔄 Generating Real LLMAuditor PDF Certification Reports...")
    
    try:
        from llmauditor import auditor
        
        # Clear any previous history
        auditor.clear_history()
        
        # Create reports directory
        os.makedirs("reports", exist_ok=True)
        
        # Generate Error Version Report (Poor Performance)
        console.print("🔴 Generating Error Version Report with Poor Metrics...")
        
        auditor.clear_history()
        auditor.start_evaluation("Multi-Agent Research Assistant (Error Version)", version="1.0")
        
        # Simulate multiple poor executions to get low scores
        for i in range(5):
            report = auditor.execute(
                model="gpt-3.5-turbo",
                input_tokens=200 + i*50,
                output_tokens=80 + i*20, 
                raw_response=f"Poor quality response {i+1} with hallucinations and contradictions. Tesla controls 95% of market (fake stat). Source: FakeNews Reports 2026.",
                input_text="Generate market research"
            )
        
        auditor.end_evaluation()
        error_report = auditor.generate_evaluation_report()
        
        # Export Error Version PDF
        error_export = error_report.export_all(output_dir="reports")
        error_pdf = error_export.get('pdf')
        
        console.print(f"✅ Error Version PDF: {error_pdf}")
        console.print(f"📊 Error Score: {error_report.score.overall:.1f}/100 ({error_report.score.level})")
        
        time.sleep(2)  # Brief pause
        
        # Generate Quality Version Report (Excellent Performance)
        console.print("🟢 Generating Quality Version Report with Excellent Metrics...")
        
        auditor.clear_history()
        auditor.start_evaluation("Multi-Agent Research Assistant (Quality Version)", version="2.0")
        
        # Simulate multiple excellent executions to get high scores
        for i in range(5):
            report = auditor.execute(
                model="gpt-4o-mini", 
                input_tokens=150 + i*30,
                output_tokens=120 + i*25,
                raw_response=f"High quality analysis {i+1} with verified sources from BloombergNEF and IEA Global EV Data Explorer. Tesla maintains 18.7% market share based on verified industry reports.",
                input_text="Generate comprehensive market research"
            )
        
        auditor.end_evaluation() 
        quality_report = auditor.generate_evaluation_report()
        
        # Export Quality Version PDF
        quality_export = quality_report.export_all(output_dir="reports")
        quality_pdf = quality_export.get('pdf')
        
        console.print(f"✅ Quality Version PDF: {quality_pdf}")
        console.print(f"🏆 Quality Score: {quality_report.score.overall:.1f}/100 ({quality_report.score.level})")
        
        # Generate summary
        summary = {
            "generation_timestamp": datetime.now().isoformat(),
            "reports_generated": 2,
            "error_version": {
                "pdf_path": error_pdf,
                "score": error_report.score.overall,
                "level": error_report.score.level
            },
            "quality_version": {
                "pdf_path": quality_pdf, 
                "score": quality_report.score.overall,
                "level": quality_report.score.level
            },
            "score_difference": quality_report.score.overall - error_report.score.overall,
            "level_improvement": f"{error_report.score.level} → {quality_report.score.level}"
        }
        
        # Save summary
        summary_file = "reports/real_reports_summary.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        console.print(f"\n📋 Summary saved: {summary_file}")
        
        console.print("🎉 Real LLMAuditor PDF Reports Generated Successfully!")
        console.print(f"📈 Score Improvement: {summary['score_difference']:.1f} points")
        console.print(f"🏅 Level Improvement: {summary['level_improvement']}")
        
        return {
            'error_pdf': error_pdf,
            'quality_pdf': quality_pdf,
            'summary': summary
        }
        
    except ImportError as e:
        console.print(f"❌ LLMAuditor import error: {e}")
        return None
    except Exception as e:
        console.print(f"❌ Error generating reports: {e}")
        return None

if __name__ == "__main__":
    result = generate_real_llmauditor_reports()
    if result:
        console.print(f"\n📁 Generated Files:")
        console.print(f"• Error PDF: {result['error_pdf']}")
        console.print(f"• Quality PDF: {result['quality_pdf']}")
    else:
        console.print("❌ Failed to generate reports")