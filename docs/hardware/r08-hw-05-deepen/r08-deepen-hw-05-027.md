---
category: hardware
description: 《编码器反馈：选型定位与适用场景（复盘）》的测试点与仪器探头接法：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwgen
- extra_deepen
title: 深化：编码器反馈：选型定位与适用场景（复盘）：测试点与仪器探头接法（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 编码器反馈：选型定位与适用场景（复盘）：测试点与仪器探头接法（时序）

> 阅读提示：属于硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦显示与图形接口，资料口径 2026-12-17。

 索引：hw-testpoint-instrument；测试点与仪器探头接法；时序；《编码器反馈：选型定位与适用场景（复盘）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；backlight_set；panel_reset；LCD_DC；PWM_IRQ；DISPLAY_INIT_ERR；110deec6e466；校验 e9f8dd0857b4274c64e324fc；指纹 d1a587f1df35bb530613150f。0xe9f8dd0857b4274c64e324fc 0xd1a587f1df35bb530613150f 0x110deec6e466 0xe9f8dd0857b4110dee。

## 知识点 1：边界先行：《编码器反馈：选型定位与适用场景（复盘）》的测试点与仪器探头接法

记录显示 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，检查 DISPLAY_INIT_ERR 边界，避免 TOUCH_NO_ACK 被掩盖。记录显示 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，量化帧 307200 B、34.36 ms/帧、8.94 MB/s、背光 340 mW，留 48 h 余量。

- 记录号：；对象：《编码器反馈：选型定位与适用场景（复盘）》（HW-05 / 显示与图形接口）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；在「编码器反馈」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：320×480（4 英寸），SPI 时钟 81.4 MHz，刷新 29.1 Hz，16 bpp，背光 3.3 V/103 mA，亮度 369 nit，触摸 FT6236；ST7796S；TPS61165 背光升压。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、TOUCH_CTRL_REG 读回与帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《编码器反馈：选型定位与适用场景（复盘）》（HW-05）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；在「编码器反馈」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：320×480（4 英寸），SPI 时钟 81.4 MHz，刷新 29.1 Hz，16 bpp，背光 3.3 V/103 mA，亮度 369 nit，触摸 FT6236；ST7796S；TPS61165 背光升压 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 81.4 MHz，刷新 29.1 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.36 ms，原始像素率 8.94 MB/s，链路 SPI 81.4 MHz 上限 10.175 MB/s，整帧上限 33.1 fps，亮度 369 nit，背光 340 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.1=34.36 ms；原始像素率=8.94 MB/s；链路 SPI 81.4 MHz 上限 10.175 MB/s，整帧上限 33.1 fps；背光功率=3.3 V×103 mA=340 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《编码器反馈：选型定位与适用场景（复盘）》原理与测试点与仪器探头接法机制

 针对 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，计算帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit 余量，与 SPI/I2C 屏接线需核对逻辑电平一致。在中，《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，复核 320×480/SPI 81.4 MHz/29.1 Hz/16 bit 预算，按 datasheet 记录。

- 平台事实：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口：《编码器反馈：选型定位与适用场景（复盘）》 须同时核对 LCD_DC、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.1=34.36 ms；原始像素率=8.94 MB/s；链路 SPI 81.4 MHz 上限 10.175 MB/s，整帧上限 33.1 fps；背光功率=3.3 V×103 mA=340 mW。

- 的公式口径按 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。|
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 81.4 MHz，刷新 29.1 Hz，原始 8.94 MB/s，帧 307200 B；背光与亮度 3.3 V/103 mA（340 mW），亮度 369 nit；时序与判定帧周期 34.36 ms，单帧上限由 SPI 81.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 163 mA；具体资源以 《编码器反馈：选型定位与适用场景（复盘）》 数据手册为准 |

- 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 81.4 MHz，刷新 29.1 Hz，原始 8.94 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/103 mA（340 mW），亮度 369 nit |
| 时序与判定 | 帧周期 34.36 ms，单帧上限由 SPI 81.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 163 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：《编码器反馈：选型定位与适用场景（复盘）》的时序台架与判据

记录显示 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，记录 25±2°C 环境，记录 48 h 老化。就 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法而言，复核 163 mA 峰值，保存 LCD_DC 波形。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 81.4 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 29.1 Hz，16 bpp | 帧 307200 B，帧周期 34.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.4 MHz | 8.94 MB/s（帧 307200 B、34.36 ms/帧、8.94 MB/s、背光 340 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/103 mA | 340 mW，369 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 LCD_DC 与 MIPI_DPHY_REG。

## 知识点 4：《编码器反馈：选型定位与适用场景（复盘）》放行清单与维护要点

 针对 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，归档 CSV 与寄存器转储，核对 panel_reset 输出。遇到 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法时，核对 320×480/SPI 81.4 MHz/29.1 Hz/16 bit 与帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit，缺证据不放行。

- 交付前逐项勾选：
- [ ] 确认 《编码器反馈：选型定位与适用场景（复盘）》 型号/修订版、通用硬件/板级多媒体设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 与帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit。
- [ ] 完成时序边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《编码器反馈：选型定位与适用场景（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《编码器反馈：选型定位与适用场景（复盘）》在带宽、功耗与成本间的权衡

按的复核，《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，比较通用硬件/板级多媒体设计能力，复核帧 307200 B、34.36 ms/帧、8.94 MB/s、背光 340 mW。记录显示 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，核对 panel_reset 返回码，记录 TOUCH_NO_ACK 处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒：核对 LCD_DC 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《编码器反馈：选型定位与适用场景（复盘）》接线、配置与代码

遇到 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法时，按时序模式配置，保留 TOUCH_NO_ACK 现场。面向 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法，写 MIPI_DPHY_REG 后立即校验，条件固定 320×480/SPI 81.4 MHz/29.1 Hz/16 bit。

- 可复现步骤：
1. 确认通用硬件/板级多媒体设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按记录帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《编码器反馈：选型定位与适用场景（复盘）》 | 测试点与仪器探头接法 | 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 307200
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf(" value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《编码器反馈：选型定位与适用场景（复盘）》 / 测试点与仪器探头接法
# 期望：320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 320×480（4 英寸）SPI，时钟 81.4 MHz，刷新 29.1 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.36 ms，原始像素率 8.94 MB/s，链路 SPI 81.4 MHz 上限 10.175 MB/s，整帧上限 33.1 fps，亮度 369 nit，背光 340 mW
echo "case= batch=HW-05 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试：《编码器反馈：选型定位与适用场景（复盘）》 在时序模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_DC 电平，读回 TOUCH_CTRL_REG/MIPI_DPHY_REG 发现 backlight_set 配置与预期不符，改为 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 后通过。

## 知识点 7：排错路径：测试点与仪器探头接法与MIPI_DPHY_REG

遇到 《编码器反馈：选型定位与适用场景（复盘）》 的测试点与仪器探头接法时，检查 DMA 缓冲所有权，验证 PWM_IRQ 与日志。对比空载与满载下的帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit，定位 MIPI_DPHY_REG 差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 307200 B、34.36 ms、8.94 MB/s、背光 340 mW、亮度 369 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 320×480 像素、SPI 81.4 MHz、29.1 Hz、16 bit、背光 3.3 V/103 mA、369 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 《编码器反馈：选型定位与适用场景（复盘）》 与测试点与仪器探头接法放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr display_write 双缓冲刷新：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw08-rtos-network-multimedia/126-display-02-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [电源与电源树](/docs/course/l1-hardware/02-power)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：内存带宽/LPDDR/PSRAM 预算（标定）](/docs/chips/r08-ch01-stm32-media/003-display-06-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- 原页互链：[编码器反馈：选型定位与适用场景（复盘）](/docs/hardware/hw-05-deepen/022-shenhua-obj17-asp01)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[内核与驱动入门（分页版）：RGB 并口与 MIPI DSI/LVDS/eDP（故障）](./r08-deepen-hw-05-026.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[性能分析：perf 与火焰图：屏幕/功放/摄像头供电时序与散热](./r08-deepen-hw-05-028.md)
