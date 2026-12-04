# src/dashboard/components.py
"""Professional UI components for the Security Dashboard"""

import streamlit as st
import pandas as pd
from typing import Dict, List, Any, Optional


# Color Palette
COLORS = {
    "primary": "#0066cc",
    "secondary": "#1e40af",
    "danger": "#dc2626",
    "success": "#16a34a",
    "warning": "#ea580c",
    "info": "#0891b2",
    "dark_bg": "#0f172a",
    "card_bg": "#1e293b",
    "border": "#475569",
    "text_primary": "#f1f5f9",
    "text_secondary": "#cbd5e1"
}


class StatusBadge:
    """Professional status badges"""
    
    @staticmethod
    def success(text: str):
        return st.markdown(f"""
        <span style="background: #16a34a; color: white; padding: 0.25rem 0.75rem; 
                    border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
            ✓ {text}
        </span>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def danger(text: str):
        return st.markdown(f"""
        <span style="background: #dc2626; color: white; padding: 0.25rem 0.75rem; 
                    border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
            ✗ {text}
        </span>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def warning(text: str):
        return st.markdown(f"""
        <span style="background: #ea580c; color: white; padding: 0.25rem 0.75rem; 
                    border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
            ⚠ {text}
        </span>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def info(text: str):
        return st.markdown(f"""
        <span style="background: #0891b2; color: white; padding: 0.25rem 0.75rem; 
                    border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
            ℹ {text}
        </span>
        """, unsafe_allow_html=True)


class MetricCard:
    """Professional metric card component"""
    
    @staticmethod
    def create(label: str, value: Any, color: str = "primary", icon: str = ""):
        """
        Create a professional metric card
        
        Args:
            label: Metric label
            value: Metric value
            color: Color theme (primary, success, danger, warning, info)
            icon: Emoji icon
        """
        color_map = {
            "primary": "#0066cc",
            "success": "#16a34a",
            "danger": "#dc2626",
            "warning": "#ea580c",
            "info": "#0891b2"
        }
        
        color_value = color_map.get(color, color_map["primary"])
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #1e293b 0%, #334155 100%); 
                    border: 1px solid #475569; border-radius: 8px; padding: 1.5rem;
                    text-align: center; transition: all 0.3s ease;
                    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);">
            <div style="font-size: 0.9rem; color: #cbd5e1; text-transform: uppercase; 
                       letter-spacing: 0.5px; font-weight: 600; margin-bottom: 0.5rem;">
                {icon} {label}
            </div>
            <div style="font-size: 2.5rem; font-weight: 700; color: {color_value}; margin: 0.5rem 0;">
                {value}
            </div>
        </div>
        """, unsafe_allow_html=True)


class Alert:
    """Professional alert components"""
    
    @staticmethod
    def success(title: str, message: str):
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, rgba(22, 163, 74, 0.1) 0%, rgba(22, 163, 74, 0.05) 100%); 
                    border-left: 4px solid #16a34a; padding: 1rem; border-radius: 6px;
                    color: #cbd5e1; margin: 1rem 0;">
            <strong style="color: #16a34a;">✓ {title}</strong><br>
            <small>{message}</small>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def error(title: str, message: str):
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, rgba(220, 38, 38, 0.1) 0%, rgba(220, 38, 38, 0.05) 100%); 
                    border-left: 4px solid #dc2626; padding: 1rem; border-radius: 6px;
                    color: #cbd5e1; margin: 1rem 0;">
            <strong style="color: #dc2626;">✗ {title}</strong><br>
            <small>{message}</small>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def warning(title: str, message: str):
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, rgba(234, 88, 12, 0.1) 0%, rgba(234, 88, 12, 0.05) 100%); 
                    border-left: 4px solid #ea580c; padding: 1rem; border-radius: 6px;
                    color: #cbd5e1; margin: 1rem 0;">
            <strong style="color: #ea580c;">⚠ {title}</strong><br>
            <small>{message}</small>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def info(title: str, message: str):
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, rgba(8, 145, 178, 0.1) 0%, rgba(8, 145, 178, 0.05) 100%); 
                    border-left: 4px solid #0891b2; padding: 1rem; border-radius: 6px;
                    color: #cbd5e1; margin: 1rem 0;">
            <strong style="color: #0891b2;">ℹ {title}</strong><br>
            <small>{message}</small>
        </div>
        """, unsafe_allow_html=True)


class DataTable:
    """Professional data table component"""
    
    @staticmethod
    def display(df: pd.DataFrame, title: str = "", use_container_width: bool = True):
        """Display a professional data table"""
        if title:
            st.markdown(f"#### {title}")
        
        st.markdown("""
        <style>
            .dataframe {
                background: #1e293b !important;
                border-radius: 8px !important;
                border: 1px solid #475569 !important;
            }
            .dataframe tbody tr:hover {
                background: #334155 !important;
            }
        </style>
        """, unsafe_allow_html=True)
        
        st.dataframe(df, use_container_width=use_container_width)


class Section:
    """Professional section component"""
    
    @staticmethod
    def header(title: str, icon: str = "📊"):
        st.markdown(f"""
        <div style="margin: 2rem 0 1rem 0;">
            <h3 style="font-size: 1.5rem; font-weight: 700; color: #f1f5f9; 
                      margin: 0; display: flex; align-items: center; gap: 0.75rem;">
                {icon} {title}
            </h3>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def divider():
        st.markdown("""
        <div style="margin: 2rem 0; border: 0; height: 2px; 
                    background: linear-gradient(90deg, transparent, #475569, transparent);"></div>
        """, unsafe_allow_html=True)


class StatBox:
    """Professional statistic box with visual indicator"""
    
    @staticmethod
    def create(
        metric_name: str,
        metric_value: str,
        change_percent: float = None,
        status: str = "neutral"
    ):
        """
        Create a professional stat box with optional change indicator
        
        Args:
            metric_name: Name of the metric
            metric_value: Current value
            change_percent: Percentage change (positive or negative)
            status: Status indicator (positive, negative, neutral)
        """
        status_colors = {
            "positive": "#16a34a",
            "negative": "#dc2626",
            "neutral": "#0066cc"
        }
        
        status_color = status_colors.get(status, status_colors["neutral"])
        
        change_html = ""
        if change_percent is not None:
            trend_icon = "↑" if change_percent >= 0 else "↓"
            trend_color = "#16a34a" if change_percent >= 0 else "#dc2626"
            change_html = f"""
            <div style="color: {trend_color}; font-size: 0.85rem; margin-top: 0.5rem;">
                {trend_icon} {abs(change_percent):.1f}%
            </div>
            """
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #1e293b 0%, #334155 100%); 
                    border: 1px solid #475569; border-left: 4px solid {status_color};
                    border-radius: 8px; padding: 1.5rem; margin: 1rem 0;
                    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);">
            <div style="color: #cbd5e1; font-size: 0.85rem; text-transform: uppercase; 
                       letter-spacing: 0.5px; font-weight: 600; margin-bottom: 0.5rem;">
                {metric_name}
            </div>
            <div style="font-size: 2rem; font-weight: 700; color: {status_color};">
                {metric_value}
            </div>
            {change_html}
        </div>
        """, unsafe_allow_html=True)


class ProgressBar:
    """Professional progress bar component"""
    
    @staticmethod
    def display(label: str, value: float, max_value: float = 100, color: str = "primary"):
        """
        Display a professional progress bar
        
        Args:
            label: Label text
            value: Current value
            max_value: Maximum value (default 100)
            color: Color theme
        """
        color_map = {
            "primary": "#0066cc",
            "success": "#16a34a",
            "danger": "#dc2626",
            "warning": "#ea580c",
            "info": "#0891b2"
        }
        
        color_value = color_map.get(color, color_map["primary"])
        percentage = (value / max_value) * 100
        
        st.markdown(f"""
        <div style="margin: 1rem 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #cbd5e1; font-weight: 600;">{label}</span>
                <span style="color: {color_value}; font-weight: 700;">{value:.1f}/{max_value:.1f}</span>
            </div>
            <div style="background: #334155; border-radius: 4px; height: 8px; overflow: hidden;">
                <div style="background: {color_value}; height: 100%; width: {percentage}%; 
                           transition: width 0.3s ease;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)


class KPI:
    """Key Performance Indicator component"""
    
    @staticmethod
    def create_grid(kpis: Dict[str, Dict[str, Any]], columns: int = 4):
        """
        Create a grid of KPIs
        
        Args:
            kpis: Dictionary with KPI data {name: {value, color, icon}}
            columns: Number of columns
        """
        cols = st.columns(columns)
        
        for idx, (name, data) in enumerate(kpis.items()):
            with cols[idx % columns]:
                color_map = {
                    "primary": "#0066cc",
                    "success": "#16a34a",
                    "danger": "#dc2626",
                    "warning": "#ea580c",
                    "info": "#0891b2"
                }
                
                color = color_map.get(data.get("color", "primary"), color_map["primary"])
                icon = data.get("icon", "📊")
                value = data.get("value", "N/A")
                
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #1e293b 0%, #334155 100%); 
                           border: 1px solid #475569; border-radius: 8px; padding: 1.5rem;
                           text-align: center; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
                    <div style="color: #cbd5e1; font-size: 0.85rem; text-transform: uppercase; 
                               letter-spacing: 0.5px; font-weight: 600; margin-bottom: 0.5rem;">
                        {name}
                    </div>
                    <div style="font-size: 1.75rem; font-weight: 700; color: {color};">
                        {value}
                    </div>
                </div>
                """, unsafe_allow_html=True)
