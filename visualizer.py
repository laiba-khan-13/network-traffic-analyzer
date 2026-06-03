import matplotlib.pyplot as plt

class Visualizer:
    def __init__(self, dataframe):
        self.df = dataframe
    
    # ============================================
    #  PIE CHART — Beautiful & Clean
    # ============================================
    def show_protocol_pie(self, save_name='protocol_chart.png'):
        """Draw a beautiful pie chart showing TCP vs UDP"""
        protocol_counts = self.df['protocol'].value_counts()
        
        # Beautiful color palette
        colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
        
        plt.figure(figsize=(9, 9))
        
        wedges, texts, autotexts = plt.pie(
            protocol_counts, 
            labels=protocol_counts.index, 
            autopct='%1.1f%%',
            colors=colors[:len(protocol_counts)],
            explode=[0.05] * len(protocol_counts),  # Slight pop-out
            shadow=True,
            startangle=140,
            textprops={'fontsize': 13, 'fontweight': 'bold'}
        )
        
        # Make percentage text white and bold
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(15)
            autotext.set_fontweight('bold')
        
        plt.title('Network Protocol Distribution', 
                  fontsize=18, fontweight='bold', pad=20, color='#2c3e50')
        
        plt.savefig(save_name, dpi=300, bbox_inches='tight', facecolor='white')
        plt.show()
        print(f" Saved pie chart as '{save_name}'")
    
    # ============================================
    #  BAR CHART — Beautiful & Clean
    # ============================================
    def show_top_talkers(self, save_name='top_talkers.png'):
        """Show top 5 IP addresses with beautiful bars"""
        top_sources = self.df['source'].value_counts().head(5)
        
        # Beautiful gradient-like colors
        colors = ['#3498db', '#2980b9', '#1abc9c', '#16a085', '#27ae60']
        
        plt.figure(figsize=(12, 7))
        
        bars = plt.bar(
            range(len(top_sources)), 
            top_sources.values, 
            color=colors,
            edgecolor='white',
            linewidth=2,
            width=0.6
        )
        
        # Add rounded tops effect with value labels
        for i, bar in enumerate(bars):
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width()/2., 
                height + 0.5,
                f'{int(height)}',
                ha='center', 
                va='bottom', 
                fontsize=12, 
                fontweight='bold',
                color='#2c3e50'
            )
        
        plt.xticks(
            range(len(top_sources)), 
            top_sources.index, 
            rotation=30, 
            ha='right',
            fontsize=11
        )
        
        plt.xlabel('IP Address', fontsize=13, fontweight='bold', color='#2c3e50')
        plt.ylabel('Number of Packets', fontsize=13, fontweight='bold', color='#2c3e50')
        plt.title('Top 5 Most Active IP Addresses', 
                  fontsize=16, fontweight='bold', pad=20, color='#2c3e50')
        
        # Light grid for readability
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        plt.ylim(0, max(top_sources.values) * 1.15)  # Add space on top
        
        # Remove top and right borders for clean look
        plt.gca().spines['top'].set_visible(False)
        plt.gca().spines['right'].set_visible(False)
        
        plt.tight_layout()
        plt.savefig(save_name, dpi=300, bbox_inches='tight', facecolor='white')
        plt.show()
        print(f" Saved bar chart as '{save_name}'")
    
    # ============================================
    #  SUMMARY REPORT
    # ============================================
    def print_summary(self):
        """Print a nice summary"""
        print("\n" + "="*55)
        print("  N E T W O R K   T R A F F I C   R E P O R T")
        print("="*55)
        print(f"  Total packets caught:    {len(self.df)}")
        print(f"  Average packet size:     {self.df['size'].mean():.2f} bytes")
        print(f"  Largest packet:          {self.df['size'].max()} bytes")
        print(f"  Smallest packet:         {self.df['size'].min()} bytes")
        print("\n   Top Protocols:")
        for proto, count in self.df['protocol'].value_counts().head().items():
            print(f"     • {proto}: {count} packets")
        print("\n   Top Destinations:")
        for dest, count in self.df['destination'].value_counts().head().items():
            print(f"     • {dest}: {count} packets")
        print("="*55)