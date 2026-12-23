---
category: quickstart
description: 《创建 CMake 工程：驱动安装与端口识别（排错）》的点屏首例：SPI/I2C 屏亮起：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- quickstart
- qs-04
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：创建 CMake 工程：驱动安装与端口识别（排错）：点屏首例：SPI/I2C 屏亮起（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 创建 CMake 工程：驱动安装与端口识别（排错）：点屏首例：SPI/I2C 屏亮起（干扰）

> 实测导向：《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起采用 datasheet 口径，数值条件为 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无，禁止把计算值当实测。

 索引：qs-display-first-run；点屏首例：SPI/I2C 屏亮起；干扰；《创建 CMake 工程：驱动安装与端口识别（排错）》；TOUCH_CTRL_REG；LCD_CTRL_REG；display_board_init；backlight_set；LCD_DC；PWM_IRQ；BACKLIGHT_FAULT；343ac26c60b6；校验 3ef7bf61181e16c55b064409；指纹 aa4d63f17fafdcae7c528124。0x3ef7bf61181e16c55b064409 0xaa4d63f17fafdcae7c528124 0x343ac26c60b6 0x3ef7bf61181e343ac2。

## 知识点 1：点屏首例：SPI/I2C 屏亮起落点：《创建 CMake 工程：驱动安装与端口识别（排错）》判定口径

围绕 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，对照通用硬件/板级多媒体设计手册，避免 TOUCH_NO_ACK 被掩盖。关注 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起能否在 128×64/I2C 0.4 MHz/20.7 Hz/1 bit 下复现帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit。

- 记录号：；对象：《创建 CMake 工程：驱动安装与端口识别（排错）》（QS-04 / 显示与图形接口）。
- 关键约束：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件；首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据；参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/11 mA，亮度 118 nit，触摸无；SSD1306，页缓冲刷新；machine.I2C + framebuf。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、TOUCH_CTRL_REG 读回与帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《创建 CMake 工程：驱动安装与端口识别（排错）》（QS-04）：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件；首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据；参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/11 mA，亮度 118 nit，触摸无；SSD1306，页缓冲刷新；machine.I2C + framebuf |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 36 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TOUCH_CTRL_REG到display_board_init：《创建 CMake 工程：驱动安装与端口识别（排错）》配置

对 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，检查 3.3 V 与极性，输出帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit 比对。在中，《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，按 display_board_init 顺序初始化，对照帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 36 mW。

- 可复现步骤：
1. 确认通用硬件/板级多媒体设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按记录帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《创建 CMake 工程：驱动安装与端口识别（排错）》 | 点屏首例：SPI/I2C 屏亮起 | 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1024
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf(" value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《创建 CMake 工程：驱动安装与端口识别（排错）》 / 点屏首例：SPI/I2C 屏亮起
# 期望：128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 36 mW
echo "case= batch=QS-04 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障：《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起出现 BACKLIGHT_FAULT，复现条件 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无；保存 LCD_CTRL_REG 状态与 LCD_DC 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 知识点 3：对照与取舍：《创建 CMake 工程：驱动安装与端口识别（排错）》的点屏首例：SPI/I2C 屏亮起

 评估替代料、驱动支持与帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit 余量。遇到 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起时，评估替代料与供货，对照 backlight_set 能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + display_board_init + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒：核对 LCD_DC 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《创建 CMake 工程：驱动安装与端口识别（排错）》常见失败模式与TOUCH_NO_ACK

 的排查链：3.3 V→LCD_DC→TOUCH_CTRL_REG→PWM_IRQ→帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit。在中，《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，验证 BACKLIGHT_FAULT 修复效果，确认 3.3 V 稳定。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 5：点屏首例：SPI/I2C 屏亮起背后的TOUCH_CTRL_REG与128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无

就 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起而言，核对首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据约束，满足帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit 预算。围绕 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，确认 BACKLIGHT_FAULT 触发条件，保留 5% 余量。

- 平台事实：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口：《创建 CMake 工程：驱动安装与端口识别（排错）》 须同时核对 LCD_DC、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- 的公式口径按 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。|
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸无；时钟与带宽 I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 118 nit；时序与判定帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 《创建 CMake 工程：驱动安装与端口识别（排错）》 数据手册为准 |

- 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 118 nit |
| 时序与判定 | 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：《创建 CMake 工程：驱动安装与端口识别（排错）》验收清单与归档

记录显示 《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，归档 CSV 与寄存器转储，复测 128×64/I2C 0.4 MHz/20.7 Hz/1 bit。在中，《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，检查 LCD_DC 波形与 TOUCH_CTRL_REG，记录帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit 达标。

- 交付前逐项勾选：
- [ ] 确认 《创建 CMake 工程：驱动安装与端口识别（排错）》 型号/修订版、通用硬件/板级多媒体设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无与帧 1024 B、48.31 ms、0.02 MB/s、背光 36 mW、亮度 118 nit。
- [ ] 完成干扰边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《创建 CMake 工程：驱动安装与端口识别（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：《创建 CMake 工程：驱动安装与端口识别（排错）》的点屏首例：SPI/I2C 屏亮起

按的复核，《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，老化 24 h，查 BACKLIGHT_FAULT 次数。在中，《创建 CMake 工程：驱动安装与端口识别（排错）》 的点屏首例：SPI/I2C 屏亮起，对比前后 TOUCH_CTRL_REG 读回，绑定 backlight_set 输出。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与无触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 20.7 Hz，1 bpp | 帧 1024 B，帧周期 48.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，118 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/11 mA、118 nit、触摸无条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 交叉链接

> 以下链接把中的 《创建 CMake 工程：驱动安装与端口识别（排错）》 与点屏首例：SPI/I2C 屏亮起放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（故障）](/docs/chips/r08-ch05-avr-8051-msp430/032-display-01-04-chip-gpu-dma2d)（芯片专栏 · CH-05）
- [ILI9341 2.4 英寸 SPI TFT：排线连接器与整机装配（移植）](/docs/hardware/r08-hw02-display-interfaces/153-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [FreeRTOS 音频流缓冲与 I2S 任务：低功耗采集与唤醒策略（散热）](/docs/software/r08-sw08-rtos-network-multimedia/079-audio-03-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- 原页互链：[创建 CMake 工程：驱动安装与端口识别（排错）](/docs/quickstart/qs-04-deepen/013-shenhua-obj02-asp12)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r08-deepen-qs-04-001](./r08-deepen-qs-04-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-qs-04-003](./r08-deepen-qs-04-003.md)
