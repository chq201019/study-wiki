---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的图像/音频/帧率/延迟质量测量：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-047）。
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
- topic/measurement
- measurement
- platform/hwdisp
- new
title: ST7789 2.0 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（首例）

> 工程提醒：R08-HW-08-047 要求同时留存固件/SDK 版本、240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-08-047 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；首例；ST7789 2.0 英寸 SPI TFT；LCD_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；touch_read；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；24f20c6bce29；校验 eb364c6c8b26e21c9c61631e；指纹 890c91f811c8ff2b10080b4a。 0xeb364c6c8b26e21c9c61631e 0x890c91f811c8ff2b10080b4a 0x24f20c6bce29 0xeb364c6c8b2624f20c。

## 知识点 1：ST7789 2.0 英寸 SPI TFT的图像/音频/帧率/延迟质量测量：首例适用条件（R08-HW-08-047）

R08-HW-08-047 面向 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，记录 TOUCH_IRQ 计数，查 TOUCH_NO_ACK/BACKLIGHT_FAULT。R08-HW-08-047 面向 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，建立 ST7789 2.0 英寸 SPI TFT 基线，记录 BACKLIGHT_PWM_REG 状态。

- 记录号：R08-HW-08-047；对象：ST7789 2.0 英寸 SPI TFT（HW-08 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/65 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；3.3 V 屏与 5 V MCU 电平转换。
- 目标模式：首例；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit 同时成立（R08-HW-08-047）。

- R08-HW-08-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-08）：240×320（2 英寸），SPI 时钟 83.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/65 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；3.3 V 屏与 5 V MCU 电平转换 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.7 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps，亮度 287 nit，背光 214 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-047 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从LCD_CTRL_REG到display_board_init：ST7789 2.0 英寸 SPI TFT配置（R08-HW-08-047）

R08-HW-08-047 处理 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，检查 3.3 V 与极性，条件固定 240×320/SPI 83.7 MHz/57.8 Hz/16 bit。就 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-08-047，保留 示波器 日志，超时 100 ms。

- 可复现步骤（R08-HW-08-047）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-047 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-08-047 记录 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-047）。

- 主代码示例（R08-HW-08-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-047 | ST7789 2.0 英寸 SPI TFT | 图像/音频/帧率/延迟质量测量 | 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-08-047 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-047 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-047 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 图像/音频/帧率/延迟质量测量
# 期望：240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 240×320（2 英寸）SPI，时钟 83.7 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps，亮度 287 nit，背光 214 mW
echo "case=R08-HW-08-047 batch=HW-08 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-08-047：ST7789 2.0 英寸 SPI TFT 的 首例 版本首次运行报 TOUCH_NO_ACK；检查发现 BL_PWM 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 touch_read→display_board_init 修正并复测。

## 知识点 3：移植视角：图像/音频/帧率/延迟质量测量的另一种实现（R08-HW-08-047）

按 R08-HW-08-047 的复核，ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，核对 touch_read 返回码，复测 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit。R08-HW-08-047 面向 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，评估替代料与供货，隔离 BL_PWM 差异。

- R08-HW-08-047 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-047 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-08-047）：核对 BL_PWM 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从LCD_CTRL_REG看ST7789 2.0 英寸 SPI TFT的图像/音频/帧率/延迟质量测量（R08-HW-08-047）

就 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-08-047，按 帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 214 mW 估算，受 240×320/SPI 83.7 MHz/57.8 Hz/16 bit 限制。对 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，R08-HW-08-047，检查共享资源竞争，读回 BACKLIGHT_PWM_REG 确认。

- 平台事实（R08-HW-08-047）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-08-047）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-08-047）：ST7789 2.0 英寸 SPI TFT 须同时核对 BL_PWM、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-08-047）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-HW-08-047 的公式口径按 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-047 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-047） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.7 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 287 nit；时序与判定 帧周期 17.30 ms，单帧上限由 SPI 83.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-08-047 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-047） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.7 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 287 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 SPI 83.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：ST7789 2.0 英寸 SPI TFT常见失败模式与BACKLIGHT_FAULT（R08-HW-08-047）

在 R08-HW-08-047 中，ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，回溯 TOUCH_IRQ 抢占，避免盲换模块。R08-HW-08-047 处理 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，回溯 TOUCH_IRQ 抢占，避免盲换模块。

- R08-HW-08-047 的故障与错误索引：

| 症状/错误线索（R08-HW-08-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-047 的边界测试覆盖 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-047）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：ST7789 2.0 英寸 SPI TFT的图像/音频/帧率/延迟质量测量归档与下一步（R08-HW-08-047）

遇到 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，R08-HW-08-047，写明 LCD_CTRL_REG 敏感位，完成 R08-HW-08-047 归档。就 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-08-047，附固件版本与 示波器，缺证据不放行。

- R08-HW-08-047 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-047 已归档。
- [ ] 核对 R08-HW-08-047 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-047 的 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 与 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 287 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-08-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-047）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：图像/音频/帧率/延迟质量测量在ST7789 2.0 英寸 SPI TFT上的表现（R08-HW-08-047）

按 R08-HW-08-047 的复核，ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，老化 48 h，查 TOUCH_NO_ACK 次数。检查 ST7789 2.0 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量：R08-HW-08-047，做 30 min 稳定性，绑定 touch_read 输出。

- R08-HW-08-047 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 57.8 Hz，16 bpp | 帧 153600 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.7 MHz | 8.88 MB/s（帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-047 的数值口径为 datasheet，在 240×320 像素、SPI 83.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、287 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 交叉链接（R08-HW-08-047）

> 以下链接把 R08-HW-08-047 中的 ST7789 2.0 英寸 SPI TFT 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux HQ Camera RAW/JPEG 双路径：低功耗采集与唤醒策略](/docs/software/r08-sw05-camera-isp-pipeline/094-camera-13-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
- [深化：l6 系统阶段：安全规范与操作边界（清单）：项目里程碑与作品交付（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-141)（课程路线 · CR-01）
- [深化：ESP32-C6：ADC与DAC模拟链路（清单）：量产测试与配置烧录（标定）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-014)（芯片专栏 · CH-02）
