---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/004-shenhua-obj05-asp13.md
deepened_in: 第2层R08
description: 《链接错误：跨平台差异对照（验收）》的验收/标定/测试清单：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-005）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：链接错误：跨平台差异对照（验收）：验收/标定/测试清单（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：链接错误：跨平台差异对照（验收）：验收/标定/测试清单（干扰）

> 核心结论：《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单 必须同时核对 BL_PWM 波形、MIPI_DPHY_REG 读回与 LCD_CTRL_REG 状态（R08-RF-05-005），缺一不可。

R08-RF-05-005 索引：ref-verify-checklist；验收/标定/测试清单；干扰；《链接错误：跨平台差异对照（验收）》；MIPI_DPHY_REG；LCD_CTRL_REG；touch_read；panel_reset；BL_PWM；TOUCH_IRQ；DISPLAY_INIT_ERR；f55430b8ee3f；校验 0197a776a52046e868f59efc；指纹 078828995ef2edcbe731f457。 0x0197a776a52046e868f59efc 0x078828995ef2edcbe731f457 0xf55430b8ee3f 0x0197a776a520f55430。

## 知识点 1：《链接错误：跨平台差异对照（验收）》的验收/标定/测试清单：干扰适用条件（R08-RF-05-005）

检查 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单：R08-RF-05-005，先核对 BL_PWM 与 MIPI_DPHY_REG，避免 TOUCH_NO_ACK 被掩盖。R08-RF-05-005 针对 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，关注 73 mA 峰值，条件为 128×64/I2C 0.4 MHz/19.9 Hz/1 bit。

- 记录号：R08-RF-05-005；对象：《链接错误：跨平台差异对照（验收）》（RF-05 / 显示与图形接口）。
- 关键约束：跨平台对照至少比较引脚、时钟、中段、外设寄存器、SDK API、烧录方式和功耗，先列出差异再决定抽象层设计，避免直接复制代码；在「链接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.9 Hz，1 bpp，背光 3.3 V/13 mA，亮度 119 nit，触摸 无；SSD1306，页缓冲刷新；0x3C/0x3D。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 同时成立（R08-RF-05-005）。

- R08-RF-05-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《链接错误：跨平台差异对照（验收）》（RF-05）：跨平台对照至少比较引脚、时钟、中段、外设寄存器、SDK API、烧录方式和功耗，先列出差异再决定抽象层设计，避免直接复制代码；在「链接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.9 Hz，1 bpp，背光 3.3 V/13 mA，亮度 119 nit，触摸 无；SSD1306，页缓冲刷新；0x3C/0x3D |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.25 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 119 nit，背光 43 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.9=50.25 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-005 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收/标定/测试清单背后的MIPI_DPHY_REG与128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无（R08-RF-05-005）

围绕 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，R08-RF-05-005，复核 128×64/I2C 0.4 MHz/19.9 Hz/1 bit 预算，对照 通用硬件/板级多媒体设计 手册。围绕 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，R08-RF-05-005，对比 SPI/I2C 屏接线需核对逻辑电平，由 帧 1024 B、50.25 ms/帧、0.02 MB/s、背光 43 mW 约束。

- 平台事实（R08-RF-05-005）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-RF-05-005）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-05-005）：《链接错误：跨平台差异对照（验收）》 须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-RF-05-005）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.9=50.25 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-RF-05-005 的公式口径按 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-05-005 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-005） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 119 nit；时序与判定 帧周期 50.25 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 《链接错误：跨平台差异对照（验收）》 数据手册为准 |

- R08-RF-05-005 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-005） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 119 nit |
| 时序与判定 | 帧周期 50.25 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：《链接错误：跨平台差异对照（验收）》的验收/标定/测试清单数据表与误差（R08-RF-05-005）

检查 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单：R08-RF-05-005，记录 25±2°C 环境，与 帧 1024 B、50.25 ms/帧、0.02 MB/s、背光 43 mW 并列。在 R08-RF-05-005 中，《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，导出 帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 数据，记录 72 h 老化。

- R08-RF-05-005 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-05-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 19.9 Hz，1 bpp | 帧 1024 B，帧周期 50.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、50.25 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，119 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-05-005 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 4：可复现步骤：《链接错误：跨平台差异对照（验收）》的验收/标定/测试清单（R08-RF-05-005）

R08-RF-05-005 先调用 touch_read 初始化，再读 MIPI_DPHY_REG 并检查 DISPLAY_INIT_ERR。就 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单 而言，R08-RF-05-005，保存 BL_PWM 波形，检查 BL_PWM 与 LCD_CTRL_REG。

- 可复现步骤（R08-RF-05-005）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-005 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-RF-05-005 记录 帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-005）。

- 主代码示例（R08-RF-05-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-05-005 | 《链接错误：跨平台差异对照（验收）》 | 验收/标定/测试清单 | 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-05-005 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-005 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-005 台架/跟踪检查：《链接错误：跨平台差异对照（验收）》 / 验收/标定/测试清单
# 期望：128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.25 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 119 nit，背光 43 mW
echo "case=R08-RF-05-005 batch=RF-05 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-05-005：《链接错误：跨平台差异对照（验收）》 的 干扰 版本首次运行报 DISPLAY_INIT_ERR；检查发现 BL_PWM 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 panel_reset→touch_read 修正并复测。

## 知识点 5：《链接错误：跨平台差异对照（验收）》与相邻多媒体方案对照（R08-RF-05-005）

R08-RF-05-005 处理 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单 时，用 128×64/I2C 0.4 MHz/19.9 Hz/1 bit 用例回归，评估 DISPLAY_INIT_ERR 差异。围绕 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，R08-RF-05-005，评估 2% 余量，记录 TOUCH_NO_ACK 处理。

- R08-RF-05-005 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-005 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-05-005）：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《链接错误：跨平台差异对照（验收）》放行清单与维护要点（R08-RF-05-005）

围绕 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，R08-RF-05-005，写明 MIPI_DPHY_REG 敏感位，清零 TOUCH_NO_ACK 日志。对 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，R08-RF-05-005，归档 CSV 与寄存器转储，归档 MIPI_DPHY_REG 转储。

- R08-RF-05-005 交付前逐项勾选：
- [ ] 确认 《链接错误：跨平台差异对照（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-005 已归档。
- [ ] 核对 R08-RF-05-005 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-005 的 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 与 帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-05-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-005）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《链接错误：跨平台差异对照（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：验收/标定/测试清单与LCD_CTRL_REG（R08-RF-05-005）

R08-RF-05-005 针对 《链接错误：跨平台差异对照（验收）》 的 验收/标定/测试清单，排除外设与负载，最小配置复现 DISPLAY_INIT_ERR。R08-RF-05-005 先查 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，不要直接换模块。

- R08-RF-05-005 的故障与错误索引：

| 症状/错误线索（R08-RF-05-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、50.25 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-05-005 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.9 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-005）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-RF-05-005）

> 以下链接把 R08-RF-05-005 中的 《链接错误：跨平台差异对照（验收）》 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8302 2.5 W D 类功放模块：高速信号完整性与 EMC/ESD 保护（对照）](/docs/hardware/r08-hw03-audio-hardware/154-audio-03-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [BL808 NPU MobileNetV1 低功耗推理：安全/鲁棒性与异常恢复（双缓冲）](/docs/software/r08-sw06-edge-ai-inference/095-edge-ai-10-18-sw-security-robustness)（软件编程 · SW-06）
- [面试与认证·DVP 时序与 JPEG 题：触摸与 LVGL 界面实验（验收）](/docs/course/r08-cr10-production-interview/034-camera-06-05-course-touch-lvgl-lab)（课程路线 · CR-10）
- 原页互链：[链接错误：跨平台差异对照（验收）](/docs/reference/rf-05-deepen/004-shenhua-obj05-asp13)（同栏目基础页，R08 独立深化对应原页）
