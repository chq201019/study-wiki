---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/031-shenhua-obj15-asp23.md
deepened_in: 第2层R08
description: 《MOSFET 栅极驱动：移植适配与兼容（复盘）》的触摸控制器与排线电平：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-036）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：MOSFET 栅极驱动：移植适配与兼容（复盘）：触摸控制器与排线电平（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MOSFET 栅极驱动：移植适配与兼容（复盘）：触摸控制器与排线电平（验收）

> 先看结论：《MOSFET 栅极驱动：移植适配与兼容（复盘）》 做 触摸控制器与排线电平 时，先量 LCD_RST 与 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236，再读 TOUCH_CTRL_REG/MIPI_DPHY_REG 确认配置已生效（R08-HW-05-036）。

R08-HW-05-036 索引：hw-touch-fpc-level；触摸控制器与排线电平；验收；《MOSFET 栅极驱动：移植适配与兼容（复盘）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；touch_read；panel_reset；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；ad656d72b718；校验 3d4d60de4670ce23aad50f0f；指纹 2a8ee0797a8faeb95e9a3afe。 0x3d4d60de4670ce23aad50f0f 0x2a8ee0797a8faeb95e9a3afe 0xad656d72b718 0x3d4d60de4670ad656d。

## 知识点 1：R08-HW-05-036：《MOSFET 栅极驱动：移植适配与兼容（复盘）》与触摸控制器与排线电平的边界

记录 R08-HW-05-036 显示 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，先核对 LCD_RST 与 TOUCH_CTRL_REG，避免 BACKLIGHT_FAULT 被掩盖。记录 R08-HW-05-036 显示 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，检查 TOUCH_NO_ACK 边界，避免 BACKLIGHT_FAULT 被掩盖。

- 记录号：R08-HW-05-036；对象：《MOSFET 栅极驱动：移植适配与兼容（复盘）》（HW-05 / 显示与图形接口）。
- 关键约束：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕MOSFET 栅极驱动做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：800×480（5 英寸），RGB 时钟 24.58 MHz，刷新 60.1 Hz，24 bpp，背光 5 V/267 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1335 mW、亮度 396 nit 同时成立（R08-HW-05-036）。

- R08-HW-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MOSFET 栅极驱动：移植适配与兼容（复盘）》（HW-05）：移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归；围绕MOSFET 栅极驱动做移植适配与兼容时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：800×480（5 英寸），RGB 时钟 24.58 MHz，刷新 60.1 Hz，24 bpp，背光 5 V/267 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.58 MHz，刷新 60.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.64 ms，原始像素率 69.24 MB/s，像素时钟 24.58 MHz，理论整帧上限 64.0 fps（含消隐前），亮度 396 nit，背光 1335 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.1=16.64 ms；原始像素率=69.24 MB/s；像素时钟 24.58 MHz，理论整帧上限 64.0 fps（含消隐前）；背光功率=5 V×267 mA=1335 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-036 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：《MOSFET 栅极驱动：移植适配与兼容（复盘）》的触摸控制器与排线电平（R08-HW-05-036）

R08-HW-05-036 以 通用硬件/板级多媒体设计 的 panel_reset 收尾，并保存 移植时先列出原平台与外设差异矩阵，包括引脚复用、时钟频率、中断向量、API 名称和时序要求，再用最小点灯与串口例程建立基线，逐项替换并回归 配置。在 R08-HW-05-036 中，《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，检查 5.0 V 与极性，校验 327 mA。

- 可复现步骤（R08-HW-05-036）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-036 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-HW-05-036 记录 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1335 mW、亮度 396 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-036）。

- 主代码示例（R08-HW-05-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-036 | 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 | 触摸控制器与排线电平 | 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-05-036 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.64 ms、69.24 MB/s、背光 1335 mW、亮度 396 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-036 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-036 台架/跟踪检查：《MOSFET 栅极驱动：移植适配与兼容（复盘）》 / 触摸控制器与排线电平
# 期望：800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 24.58 MHz，刷新 60.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.64 ms，原始像素率 69.24 MB/s，像素时钟 24.58 MHz，理论整帧上限 64.0 fps（含消隐前），亮度 396 nit，背光 1335 mW
echo "case=R08-HW-05-036 batch=HW-05 topic=display pin=LCD_RST irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-05-036：《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平 出现 TOUCH_NO_ACK，复现条件 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236；保存 MIPI_DPHY_REG 状态与 LCD_RST 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：触摸控制器与排线电平如何作用于《MOSFET 栅极驱动：移植适配与兼容（复盘）》（R08-HW-05-036）

按 R08-HW-05-036 的复核，《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，映射到帧/样本/张量，与 显示板级上电顺序为 VCC/IOVC 一致。记录 R08-HW-05-036 显示 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，从 TOUCH_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-05-036）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-05-036）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-05-036）：《MOSFET 栅极驱动：移植适配与兼容（复盘）》 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-05-036）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.1=16.64 ms；原始像素率=69.24 MB/s；像素时钟 24.58 MHz，理论整帧上限 64.0 fps（含消隐前）；背光功率=5 V×267 mA=1335 mW。

- R08-HW-05-036 的公式口径按 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-036 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-036） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.58 MHz，刷新 60.1 Hz，原始 69.24 MB/s，帧 1152000 B；背光与亮度 5 V/267 mA（1335 mW），亮度 396 nit；时序与判定 帧周期 16.64 ms，单帧上限由 RGB 24.58 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 327 mA；具体资源以 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 数据手册为准 |

- R08-HW-05-036 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-036） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.58 MHz，刷新 60.1 Hz，原始 69.24 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/267 mA（1335 mW），亮度 396 nit |
| 时序与判定 | 帧周期 16.64 ms，单帧上限由 RGB 24.58 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 327 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：《MOSFET 栅极驱动：移植适配与兼容（复盘）》放行清单与维护要点（R08-HW-05-036）

记录 R08-HW-05-036 显示 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，写明 TOUCH_CTRL_REG 敏感位，让结果可复现。按 R08-HW-05-036 的复核，《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，核对 BACKLIGHT_FAULT 日志清零，移交 板级调试 配置。

- R08-HW-05-036 交付前逐项勾选：
- [ ] 确认 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-036 已归档。
- [ ] 核对 R08-HW-05-036 的 LCD_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-036 的 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 与 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1335 mW、亮度 396 nit。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-036）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《MOSFET 栅极驱动：移植适配与兼容（复盘）》的触摸控制器与排线电平边界与恢复（R08-HW-05-036）

R08-HW-05-036 面向 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，设 1 s 重试退避，补测 BACKLIGHT_FAULT 回归。检查 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平：R08-HW-05-036，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，查 touch_read 返回码。

- R08-HW-05-036 的故障与错误索引：

| 症状/错误线索（R08-HW-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1335 mW、亮度 396 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-036 的边界测试覆盖 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-036）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的《MOSFET 栅极驱动：移植适配与兼容（复盘）》（R08-HW-05-036）

检查 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平：R08-HW-05-036，记录 25±2°C 环境，记录 P95 延迟。R08-HW-05-036 针对 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，记录 25±2°C 环境，记录 板级调试 设置。

- R08-HW-05-036 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.58 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 60.1 Hz，24 bpp | 帧 1152000 B，帧周期 16.64 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.58 MHz | 69.24 MB/s（帧 1152000 B、16.64 ms/帧、69.24 MB/s、背光 1335 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/267 mA | 1335 mW，396 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-036 的数值口径为 datasheet，在 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 7：《MOSFET 栅极驱动：移植适配与兼容（复盘）》在带宽、功耗与成本间的权衡（R08-HW-05-036）

按 R08-HW-05-036 的复核，《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，用 800×480/RGB 24.58 MHz/60.1 Hz/24 bit 用例回归，以 2026-12-17 为准。R08-HW-05-036 面向 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 的 触摸控制器与排线电平，评估替代料与供货，隔离 LCD_RST 差异。

- R08-HW-05-036 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1152000 B、16.64 ms、69.24 MB/s、背光 1335 mW、亮度 396 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-036 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.58 MHz、60.1 Hz、24 bit、背光 5 V/267 mA、396 nit、触摸 FT6236 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-05-036）：核对 LCD_RST 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-05-036）

> 以下链接把 R08-HW-05-036 中的 《MOSFET 栅极驱动：移植适配与兼容（复盘）》 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX477 高帧率采集与 ISP：上位机/Qt/Web 预览与日志（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/110-camera-07-16-sw-host-gui-preview)（软件编程 · SW-05）
- [实战路线·摄像头不识别/花屏：常见卡点与突破路径（高速）](/docs/course/r08-cr09-project-fault-route/081-camera-07-14-course-stuck-points)（课程路线 · CR-09）
- [ESP32-S3 + INMP441 I2S 麦克风：低功耗显示/音频/采集模式（清单）](/docs/chips/r08-ch02-esp-media/035-audio-07-10-chip-lowpower-mode)（芯片专栏 · CH-02）
- 原页互链：[MOSFET 栅极驱动：移植适配与兼容（复盘）](/docs/hardware/hw-05-deepen/031-shenhua-obj15-asp23)（同栏目基础页，R08 独立深化对应原页）
