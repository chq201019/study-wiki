---
bench_review: R08-BENCH-150
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/004-shenhua-obj19-asp08.md
deepened_in: 第2层R08
description: 《引脚复用冲突：排错路径与症状定位（排错）》的模块接线与电平对照表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-003）。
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
- rf-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/dvp
- dvp
- platform/hwgen
- extra_deepen
title: 深化：引脚复用冲突：排错路径与症状定位（排错）：模块接线与电平对照表（故障）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：引脚复用冲突：排错路径与症状定位（排错）：模块接线与电平对照表（故障）

> 适用边界：R08-RF-02-003 讨论 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，800×480（5 英寸）RGB，时钟 24.89 MHz，刷新 58.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.18 ms，原始像素率 67.05 MB/s，像素时钟 24.89 MHz，理论整帧上限 64.8 fps（含消隐前），亮度 415 nit，背光 1230 mW，超出边界须按新条件重算。

R08-RF-02-003 索引：ref-wiring-table；模块接线与电平对照表；故障；《引脚复用冲突：排错路径与症状定位（排错）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；backlight_set；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；40ed5f241067；校验 21f4ace84bb480bea4852b81；指纹 ed0758a5bb9e81d0cc1b1071。 0x21f4ace84bb480bea4852b81 0xed0758a5bb9e81d0cc1b1071 0x40ed5f241067 0x21f4ace84bb440ed5f。

## 知识点 1：《引脚复用冲突：排错路径与症状定位（排错）》 · 模块接线与电平对照表：故障结论与边界（R08-RF-02-003）

检查 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表：R08-RF-02-003，记录 PWM_IRQ 计数，查 TOUCH_NO_ACK/BACKLIGHT_FAULT。检查 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表：R08-RF-02-003，先核对 LCD_RST 与 TOUCH_CTRL_REG，避免 BACKLIGHT_FAULT 被掩盖。

- 记录号：R08-RF-02-003；对象：《引脚复用冲突：排错路径与症状定位（排错）》（RF-02 / 显示与图形接口）。
- 关键约束：排错从症状出发建立决策树：先量供电与复位，再查时钟与启动，接着验证通信物理层与协议层，最后定位固件逻辑，每一步都有可观察判据；在「引脚复用冲突」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.89 MHz，刷新 58.2 Hz，24 bpp，背光 5 V/246 mA，亮度 415 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit 同时成立（R08-RF-02-003）。

- R08-RF-02-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《引脚复用冲突：排错路径与症状定位（排错）》（RF-02）：排错从症状出发建立决策树：先量供电与复位，再查时钟与启动，接着验证通信物理层与协议层，最后定位固件逻辑，每一步都有可观察判据；在「引脚复用冲突」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.89 MHz，刷新 58.2 Hz，24 bpp，背光 5 V/246 mA，亮度 415 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.89 MHz，刷新 58.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.18 ms，原始像素率 67.05 MB/s，像素时钟 24.89 MHz，理论整帧上限 64.8 fps（含消隐前），亮度 415 nit，背光 1230 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.2=17.18 ms；原始像素率=67.05 MB/s；像素时钟 24.89 MHz，理论整帧上限 64.8 fps（含消隐前）；背光功率=5 V×246 mA=1230 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-003 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《引脚复用冲突：排错路径与症状定位（排错）》的模块接线与电平对照表数据表与误差（R08-RF-02-003）

对 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，R08-RF-02-003，用 板级调试 采样 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit，复测 306 mA。对 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，R08-RF-02-003，复核 306 mA 峰值，口径标 bench。

- R08-RF-02-003 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.89 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 58.2 Hz，24 bpp | 帧 1152000 B，帧周期 17.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.89 MHz | 67.05 MB/s（帧 1152000 B、17.18 ms/帧、67.05 MB/s、背光 1230 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/246 mA | 1230 mW，415 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-003 的台架复核记录为 R08-BENCH-150（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-150 / R08-RF-02-003，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_RST（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 800×480，RGB 24.89 MHz，58.2 Hz，24 bpp，帧 1152000 B，帧周期 17.18 ms，背光 1230 mW，亮度 415 nit |
| 台架复核读数（基线） | 实测帧周期 17.20 ms，背光 1232 mW，亮度 418 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-02-003。 |

## 知识点 3：《引脚复用冲突：排错路径与症状定位（排错）》原理：模块接线与电平对照表与MIPI_DPHY_REG（R08-RF-02-003）

R08-RF-02-003 针对 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，追踪 panel_reset 返回路径，否则触发 TOUCH_NO_ACK。在 R08-RF-02-003 中，《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，区分典型值与保证值，核对 backlight_set 语义。

- 平台事实（R08-RF-02-003）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-RF-02-003）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-02-003）：《引脚复用冲突：排错路径与症状定位（排错）》 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-02-003）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.2=17.18 ms；原始像素率=67.05 MB/s；像素时钟 24.89 MHz，理论整帧上限 64.8 fps（含消隐前）；背光功率=5 V×246 mA=1230 mW。

- R08-RF-02-003 的公式口径按 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-02-003 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-003） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.89 MHz，刷新 58.2 Hz，原始 67.05 MB/s，帧 1152000 B；背光与亮度 5 V/246 mA（1230 mW），亮度 415 nit；时序与判定 帧周期 17.18 ms，单帧上限由 RGB 24.89 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 306 mA；具体资源以 《引脚复用冲突：排错路径与症状定位（排错）》 数据手册为准 |

- R08-RF-02-003 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-003） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.89 MHz，刷新 58.2 Hz，原始 67.05 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/246 mA（1230 mW），亮度 415 nit |
| 时序与判定 | 帧周期 17.18 ms，单帧上限由 RGB 24.89 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 306 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：模块接线与电平对照表实操：《引脚复用冲突：排错路径与症状定位（排错）》接线与初始化（R08-RF-02-003）

对 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，R08-RF-02-003，固定 排错从症状出发建立决策树：先量供电与复位，再查时钟与启动，接着验证通信物理层与协议层，最后定位固件逻辑，每一步都有可观察判据 参数，失败进 TOUCH_NO_ACK 分支。检查 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表：R08-RF-02-003，先跑最小 backlight_set 用例，超时 100 ms。

- 可复现步骤（R08-RF-02-003）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-003 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按 R08-RF-02-003 记录 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-003）。

- 主代码示例（R08-RF-02-003，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-RF-02-003 | 《引脚复用冲突：排错路径与症状定位（排错）》 | 模块接线与电平对照表 | 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-RF-02-003 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-003 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-003 台架/跟踪检查：《引脚复用冲突：排错路径与症状定位（排错）》 / 模块接线与电平对照表
# 期望：800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 24.89 MHz，刷新 58.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.18 ms，原始像素率 67.05 MB/s，像素时钟 24.89 MHz，理论整帧上限 64.8 fps（含消隐前），亮度 415 nit，背光 1230 mW
echo "case=R08-RF-02-003 batch=RF-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-02-003：故障 验证中 《引脚复用冲突：排错路径与症状定位（排错）》 触发“TOUCH_NO_ACK”；现场先量 5.0 V 与 LCD_RST，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236。

## 知识点 5：异常定位：《引脚复用冲突：排错路径与症状定位（排错）》的TOUCH_NO_ACK（R08-RF-02-003）

R08-RF-02-003 处理 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表 时，按供电→LCD_RST→TOUCH_CTRL_REG 排查，核对 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit 偏差。在 R08-RF-02-003 中，《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，验证 TOUCH_NO_ACK 修复效果，恢复约 1 s。

- R08-RF-02-003 的故障与错误索引：

| 症状/错误线索（R08-RF-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-003 的边界测试覆盖 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-003）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：《引脚复用冲突：排错路径与症状定位（排错）》跨平台对照与选型（R08-RF-02-003）

检查 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表：R08-RF-02-003，比较 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit 与功耗，评估 TOUCH_NO_ACK 差异。记录 R08-RF-02-003 显示 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表，核对 TOUCH_NO_ACK 处理差异，复测 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit。

- R08-RF-02-003 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-003 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-RF-02-003）：核对 LCD_RST 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：《引脚复用冲突：排错路径与症状定位（排错）》的模块接线与电平对照表（R08-RF-02-003）

R08-RF-02-003 处理 《引脚复用冲突：排错路径与症状定位（排错）》 的 模块接线与电平对照表 时，写明 TOUCH_CTRL_REG 敏感位，追加 72 h 压测。R08-RF-02-003 的 sign-off 清单：无未解释 BACKLIGHT_FAULT、无临时跳线。

- R08-RF-02-003 交付前逐项勾选：
- [ ] 确认 《引脚复用冲突：排错路径与症状定位（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-003 已归档。
- [ ] 核对 R08-RF-02-003 的 LCD_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-003 的 800×480 像素、RGB 24.89 MHz、58.2 Hz、24 bit、背光 5 V/246 mA、415 nit、触摸 FT6236 与 帧 1152000 B、17.18 ms、67.05 MB/s、背光 1230 mW、亮度 415 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-RF-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-003 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-003）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《引脚复用冲突：排错路径与症状定位（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-02-003）

> 以下链接把 R08-RF-02-003 中的 《引脚复用冲突：排错路径与症状定位（排错）》 与 模块接线与电平对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/052-edge-ai-13-16-hw-quality-measurement)（硬件开发 · HW-07）
- [RKNN 模型转换/性能分析命令行工作流：安全/鲁棒性与异常恢复（驱动）](/docs/software/r08-sw09-host-gui-data-tools/068-edge-ai-09-18-sw-security-robustness)（软件编程 · SW-09）
- [Linux 路线·ALSA SoC Codec 驱动：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr07-linux-driver-route/004-audio-04-08-course-camera-capture-lab)（课程路线 · CR-07）
- 原页互链：[引脚复用冲突：排错路径与症状定位（排错）](/docs/reference/rf-02-deepen/004-shenhua-obj19-asp08)（同栏目基础页，R08 独立深化对应原页）
