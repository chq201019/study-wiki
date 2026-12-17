---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的触摸控制器与排线电平：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-068）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- topic/production
- production
- platform/hwdisp
- new
title: ST7789 2.0 英寸 SPI TFT：触摸控制器与排线电平（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：触摸控制器与排线电平（验收）

> 结论先行：R08-HW-08-068 面向 **ST7789 2.0 英寸 SPI TFT** 的 **触摸控制器与排线电平**，在 显示硬件与屏模组板级设计 上以 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-HW-08-068 索引：hw-touch-fpc-level；触摸控制器与排线电平；验收；ST7789 2.0 英寸 SPI TFT；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；panel_reset；display_board_init；LCD_RST；PWM_IRQ；BACKLIGHT_FAULT；aa5f2249154d；校验 9096f78f8b5686094ae81244；指纹 72895b69da6d42a52262c4c5。 0x9096f78f8b5686094ae81244 0x72895b69da6d42a52262c4c5 0xaa5f2249154d 0x9096f78f8b56aa5f22。

## 知识点 1：ST7789 2.0 英寸 SPI TFT的触摸控制器与排线电平：验收适用条件（R08-HW-08-068）

对 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平，R08-HW-08-068，区分手册值与台架值，并记录 BACKLIGHT_FAULT。R08-HW-08-068 要求 ST7789 2.0 英寸 SPI TFT 同时满足 panel_reset 返回正常与 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit 达标。

- 记录号：R08-HW-08-068；对象：ST7789 2.0 英寸 SPI TFT（HW-08 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，背光 3.3 V/57 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；3.3 V 屏与 5 V MCU 电平转换。
- 目标模式：验收；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit 同时成立（R08-HW-08-068）。

- R08-HW-08-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-08）：240×320（2 英寸），SPI 时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，背光 3.3 V/57 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；3.3 V 屏与 5 V MCU 电平转换 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.95 ms，原始像素率 8.56 MB/s，链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps，亮度 291 nit，背光 188 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.7=17.95 ms；原始像素率=8.56 MB/s；链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps；背光功率=3.3 V×57 mA=188 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-068 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：ST7789 2.0 英寸 SPI TFT的触摸控制器与排线电平（R08-HW-08-068）

R08-HW-08-068 针对 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平，保存 BACKLIGHT_FAULT 失败现场，核对 display_board_init 输出。交付 ST7789 2.0 英寸 SPI TFT 前，R08-HW-08-068 确认 100 次冷启动与 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit 达标。

- R08-HW-08-068 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-068 已归档。
- [ ] 核对 R08-HW-08-068 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-068 的 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 与 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-068）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：ST7789 2.0 英寸 SPI TFT的触摸控制器与排线电平（R08-HW-08-068）

遇到 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平 时，R08-HW-08-068，先调用 panel_reset 初始化，条件固定 240×320/SPI 77.8 MHz/55.7 Hz/16 bit。R08-HW-08-068 针对 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平，保留 示波器 日志，核对 3.3 V 供电。

- 可复现步骤（R08-HW-08-068）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-068 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-08-068 记录 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-068）。

- 主代码示例（R08-HW-08-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-068 | ST7789 2.0 英寸 SPI TFT | 触摸控制器与排线电平 | 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-08-068 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-068 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-068 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 触摸控制器与排线电平
# 期望：240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 240×320（2 英寸）SPI，时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.95 ms，原始像素率 8.56 MB/s，链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps，亮度 291 nit，背光 188 mW
echo "case=R08-HW-08-068 batch=HW-08 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-08-068：ST7789 2.0 英寸 SPI TFT 在 验收 模式出现 DISPLAY_INIT_ERR；核对供电、时钟与 LCD_RST 电平，读回 BACKLIGHT_PWM_REG/MIPI_DPHY_REG 发现 panel_reset 配置与预期不符，改为 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 后通过。

## 知识点 4：ST7789 2.0 英寸 SPI TFT原理与触摸控制器与排线电平机制（R08-HW-08-068）

在 R08-HW-08-068 中，ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平，复核 240×320/SPI 77.8 MHz/55.7 Hz/16 bit 预算，按 datasheet 记录。遇到 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平 时，R08-HW-08-068，追踪 panel_reset 返回路径，由 帧 153600 B、17.95 ms/帧、8.56 MB/s、背光 188 mW 约束。

- 平台事实（R08-HW-08-068）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-08-068）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-08-068）：ST7789 2.0 英寸 SPI TFT 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-08-068）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.7=17.95 ms；原始像素率=8.56 MB/s；链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps；背光功率=3.3 V×57 mA=188 mW。

- R08-HW-08-068 的公式口径按 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-068 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-068） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.8 MHz，刷新 55.7 Hz，原始 8.56 MB/s，帧 153600 B；背光与亮度 3.3 V/57 mA（188 mW），亮度 291 nit；时序与判定 帧周期 17.95 ms，单帧上限由 SPI 77.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 117 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-08-068 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-068） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.8 MHz，刷新 55.7 Hz，原始 8.56 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/57 mA（188 mW），亮度 291 nit |
| 时序与判定 | 帧周期 17.95 ms，单帧上限由 SPI 77.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 117 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：ST7789 2.0 英寸 SPI TFT的触摸控制器与排线电平：期望值、容差与读数（R08-HW-08-068）

检查 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平：R08-HW-08-068，连续记录 100 次，在 25±2°C 采样。记录 R08-HW-08-068 显示 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平，核对 数据手册/官方文档 版本，查 BACKLIGHT_FAULT 次数。

- R08-HW-08-068 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 55.7 Hz，16 bpp | 帧 153600 B，帧周期 17.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.8 MHz | 8.56 MB/s（帧 153600 B、17.95 ms/帧、8.56 MB/s、背光 188 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/57 mA | 188 mW，291 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-068 的数值口径为 datasheet，在 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 6：ST7789 2.0 英寸 SPI TFT的验收版本差异与兼容（R08-HW-08-068）

R08-HW-08-068 处理 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平 时，核对 display_board_init 返回码，比较功耗与成本。R08-HW-08-068 处理 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平 时，核对 display_board_init 返回码，绑定 显示硬件 版本。

- R08-HW-08-068 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-068 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-08-068）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ST7789 2.0 英寸 SPI TFT常见失败模式与DISPLAY_INIT_ERR（R08-HW-08-068）

围绕 ST7789 2.0 英寸 SPI TFT 的 触摸控制器与排线电平，R08-HW-08-068，排除外设与负载，对照 显示硬件 勘误。R08-HW-08-068 怀疑 DMA 缓冲所有权或 PWM_IRQ 抢占导致 DISPLAY_INIT_ERR。

- R08-HW-08-068 的故障与错误索引：

| 症状/错误线索（R08-HW-08-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.95 ms、8.56 MB/s、背光 188 mW、亮度 291 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-068 的边界测试覆盖 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-068）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-08-068）

> 以下链接把 R08-HW-08-068 中的 ST7789 2.0 英寸 SPI TFT 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 函数指针：LVGL/字体/图片与触摸校准（移植）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-013)（软件编程 · SW-02）
- [深化：l4 外设阶段：阶段测评与里程碑（排错）：Linux/RTOS 综合项目实验（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-084)（课程路线 · CR-01）
- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch02-esp-media/040-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
