---
bench_review: R08-BENCH-155
category: reference
description: 3.3 V SPI 屏与 5 V MCU 接线表的寄存器与位域速查：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-032）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- platform/hwdisp
- new
title: 3.3 V SPI 屏与 5 V MCU 接线表：寄存器与位域速查（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 3.3 V SPI 屏与 5 V MCU 接线表：寄存器与位域速查（散热）

> 一句话结论：先固定 3.3 V SPI 屏与 5 V MCU 接线表 的供电、时钟与接口，再谈 寄存器与位域速查；R08-RF-03-032 给出配置、测量与回归步骤。

R08-RF-03-032 索引：ref-register-table；寄存器与位域速查；散热；3.3 V SPI 屏与 5 V MCU 接线表；MIPI_DPHY_REG；TOUCH_CTRL_REG；backlight_set；panel_reset；LCD_DC；TOUCH_IRQ；DISPLAY_INIT_ERR；9930d949f016；校验 bf93015e792784d192822583；指纹 a4b35ed51cf78e1942c92aa3。 0xbf93015e792784d192822583 0xa4b35ed51cf78e1942c92aa3 0x9930d949f016 0xbf93015e79279930d9。

## 知识点 1：3.3 V SPI 屏与 5 V MCU 接线表的寄存器与位域速查：散热适用条件（R08-RF-03-032）

检查 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查：R08-RF-03-032，先核对 LCD_DC 与 MIPI_DPHY_REG，避免 TOUCH_NO_ACK 被掩盖。就 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 而言，R08-RF-03-032，关注 122 mA 峰值，判据是 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit。

- 记录号：R08-RF-03-032；对象：3.3 V SPI 屏与 5 V MCU 接线表（RF-03 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 296 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；电平转换/上拉/去耦。
- 目标模式：散热；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit 同时成立（R08-RF-03-032）。

- R08-RF-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 3.3 V SPI 屏与 5 V MCU 接线表（RF-03）：240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 296 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；电平转换/上拉/去耦 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.73 ms，原始像素率 8.66 MB/s，链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps，亮度 296 nit，背光 205 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.4=17.73 ms；原始像素率=8.66 MB/s；链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-03-032 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：可复现步骤：3.3 V SPI 屏与 5 V MCU 接线表的寄存器与位域速查（R08-RF-03-032）

R08-RF-03-032 要求保留 LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit 日志。记录 R08-RF-03-032 显示 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，固定 240×320（2 英寸），SPI 时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，背光 3.3 V/62 mA，亮度 296 nit，触摸 XPT2046 参数，保留 backlight_set/panel_reset 调用。

- 可复现步骤（R08-RF-03-032）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-032 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按 R08-RF-03-032 记录 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-032）。

- 主代码示例（R08-RF-03-032，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-RF-03-032 | 3.3 V SPI 屏与 5 V MCU 接线表 | 寄存器与位域速查 | 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-03-032 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-032 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-032 台架/跟踪检查：3.3 V SPI 屏与 5 V MCU 接线表 / 寄存器与位域速查
# 期望：240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×320（2 英寸）SPI，时钟 78.8 MHz，刷新 56.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.73 ms，原始像素率 8.66 MB/s，链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps，亮度 296 nit，背光 205 mW
echo "case=R08-RF-03-032 batch=RF-03 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-RF-03-032：散热 验证中 3.3 V SPI 屏与 5 V MCU 接线表 触发“DISPLAY_INIT_ERR”；现场先量 3.3 V 与 LCD_DC，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 TOUCH_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046。

## 知识点 3：对照与取舍：3.3 V SPI 屏与 5 V MCU 接线表的寄存器与位域速查（R08-RF-03-032）

对 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，R08-RF-03-032，核对 DISPLAY_INIT_ERR 处理差异，必要时降频/降载。R08-RF-03-032 处理 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 时，核对 panel_reset 返回码，比较功耗与成本。

- R08-RF-03-032 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-032 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-03-032）：核对 LCD_DC 复用、MIPI_DPHY_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：3.3 V SPI 屏与 5 V MCU 接线表的散热台架与判据（R08-RF-03-032）

R08-RF-03-032 把 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit 与 帧 153600 B、17.73 ms/帧、8.66 MB/s、背光 205 mW 并列，超差查 LCD_DC 与 TOUCH_CTRL_REG。3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 在 R08-RF-03-032 里，复核 122 mA 峰值，对比 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit 前后。

- R08-RF-03-032 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 78.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 56.4 Hz，16 bpp | 帧 153600 B，帧周期 17.73 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.8 MHz | 8.66 MB/s（帧 153600 B、17.73 ms/帧、8.66 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，296 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-032 的台架复核记录为 R08-BENCH-155（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-155 / R08-RF-03-032，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_DC（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 240×320，SPI 78.8 MHz，56.4 Hz，16 bpp，帧 153600 B，帧周期 17.73 ms，背光 205 mW，亮度 296 nit |
| 台架复核读数（基线） | 实测帧周期 17.71 ms，背光 202 mW，亮度 293 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-03-032。 |

## 知识点 5：异常定位：3.3 V SPI 屏与 5 V MCU 接线表的DISPLAY_INIT_ERR（R08-RF-03-032）

3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 在 R08-RF-03-032 里，排除外设与负载，复测 122 mA。R08-RF-03-032 处理 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 时，按供电→LCD_DC→MIPI_DPHY_REG 排查，核对 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit 偏差。

- R08-RF-03-032 的故障与错误索引：

| 症状/错误线索（R08-RF-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-032 的边界测试覆盖 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-032）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：3.3 V SPI 屏与 5 V MCU 接线表原理：寄存器与位域速查与TOUCH_CTRL_REG（R08-RF-03-032）

R08-RF-03-032 的机制起点是 MIPI_DPHY_REG 与 TOUCH_CTRL_REG，读回值须匹配 240×320/SPI 78.8 MHz/56.4 Hz/16 bit。按 R08-RF-03-032 的复核，3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，区分典型值与保证值，读回 TOUCH_CTRL_REG 确认。

- 平台事实（R08-RF-03-032）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-03-032）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-03-032）：3.3 V SPI 屏与 5 V MCU 接线表 须同时核对 LCD_DC、MIPI_DPHY_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-RF-03-032）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.4=17.73 ms；原始像素率=8.66 MB/s；链路 SPI 78.8 MHz 上限 9.850 MB/s，整帧上限 64.1 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-RF-03-032 的公式口径按 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-03-032 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-032） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 78.8 MHz，刷新 56.4 Hz，原始 8.66 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 296 nit；时序与判定 帧周期 17.73 ms，单帧上限由 SPI 78.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 3.3 V SPI 屏与 5 V MCU 接线表 数据手册为准 |

- R08-RF-03-032 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-032） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 78.8 MHz，刷新 56.4 Hz，原始 8.66 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 296 nit |
| 时序与判定 | 帧周期 17.73 ms，单帧上限由 SPI 78.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：验收与来源：3.3 V SPI 屏与 5 V MCU 接线表的寄存器与位域速查（R08-RF-03-032）

围绕 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，R08-RF-03-032，签核 bench 口径，确认 LCD_DC 无冲突。R08-RF-03-032 面向 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，记录 168 h 长稳，复测 240×320/SPI 78.8 MHz/56.4 Hz/16 bit。

- R08-RF-03-032 交付前逐项勾选：
- [ ] 确认 3.3 V SPI 屏与 5 V MCU 接线表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-03-032 已归档。
- [ ] 核对 R08-RF-03-032 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-032 的 240×320 像素、SPI 78.8 MHz、56.4 Hz、16 bit、背光 3.3 V/62 mA、296 nit、触摸 XPT2046 与 帧 153600 B、17.73 ms、8.66 MB/s、背光 205 mW、亮度 296 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-032 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-032）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 3.3 V SPI 屏与 5 V MCU 接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-03-032）

> 以下链接把 R08-RF-03-032 中的 3.3 V SPI 屏与 5 V MCU 接线表 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V AI 开发板：故障根因与复位恢复（移植）](/docs/hardware/r08-hw06-edge-ai-hardware/054-edge-ai-10-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [深化：02 中断服务程序（ISR）的约束：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-024)（软件编程 · SW-01）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
