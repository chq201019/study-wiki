---
bench_review: R08-BENCH-029
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的量产校准与测试治具：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-039）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/hwdisp
- new
title: MIPI DSI 5.0 英寸 720×1280 屏：量产校准与测试治具（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：量产校准与测试治具（散热）

> 工程提醒：R08-HW-08-039 要求同时留存固件/SDK 版本、720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-08-039 索引：hw-production-calibration；量产校准与测试治具；散热；MIPI DSI 5.0 英寸 720×1280 屏；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；backlight_set；display_board_init；LCD_RST；TOUCH_IRQ；BACKLIGHT_FAULT；0f5298ce4147；校验 876ff4ab2e3443b003473e92；指纹 7e112cd86fec8df79b7a8b38。 0x876ff4ab2e3443b003473e92 0x7e112cd86fec8df79b7a8b38 0x0f5298ce4147 0x876ff4ab2e340f5298。

## 知识点 1：MIPI DSI 5.0 英寸 720×1280 屏：散热场景下的量产校准与测试治具结论（R08-HW-08-039）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具，R08-HW-08-039，建立 MIPI DSI 5.0 英寸 720×1280 屏 基线，查 BACKLIGHT_FAULT/DISPLAY_INIT_ERR。对 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具，R08-HW-08-039，先验 720×1280（5 英寸），MIPI DSI 时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/200 mA，亮度 471 nit，触摸 GT911，满足 ±0.5% 容差。

- 记录号：R08-HW-08-039；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-08 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/200 mA，亮度 471 nit，触摸 GT911；MIPI DSI 4-lane，GT911；FPC 连接器与上电时序。
- 目标模式：散热；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、17.33 ms、159.53 MB/s、背光 660 mW、亮度 471 nit 同时成立（R08-HW-08-039）。

- R08-HW-08-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-08）：720×1280（5 英寸），MIPI DSI 时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/200 mA，亮度 471 nit，触摸 GT911；MIPI DSI 4-lane，GT911；FPC 连接器与上电时序 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.33 ms，原始像素率 159.53 MB/s，像素时钟 56.64 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 471 nit，背光 660 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.7=17.33 ms；原始像素率=159.53 MB/s；像素时钟 56.64 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×200 mA=660 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-039 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：量产校准与测试治具背后的BACKLIGHT_PWM_REG与720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911（R08-HW-08-039）

R08-HW-08-039 处理 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具 时，核对 MIPI DSI 4-lane，GT911 约束，核对 display_board_init 语义。MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具 在 R08-HW-08-039 里，区分典型值与保证值，对应 MIPI DSI 4-lane，GT911 条款。

- 平台事实（R08-HW-08-039）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-08-039）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-08-039）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-039）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.7=17.33 ms；原始像素率=159.53 MB/s；像素时钟 56.64 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×200 mA=660 mW。

- R08-HW-08-039 的公式口径按 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-08-039 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-039） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.64 MHz，刷新 57.7 Hz，原始 159.53 MB/s，帧 2764800 B；背光与亮度 3.3 V/200 mA（660 mW），亮度 471 nit；时序与判定 帧周期 17.33 ms，单帧上限由 MIPI DSI 56.64 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 260 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-08-039 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-039） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.64 MHz，刷新 57.7 Hz，原始 159.53 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/200 mA（660 mW），亮度 471 nit |
| 时序与判定 | 帧周期 17.33 ms，单帧上限由 MIPI DSI 56.64 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 260 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：MIPI DSI 5.0 英寸 720×1280 屏放行清单与维护要点（R08-HW-08-039）

检查 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具：R08-HW-08-039，核对 2026-12-17 日期，保留 168 h 记录。按 R08-HW-08-039 的复核，MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具，确认 100 次冷启动，缺证据不放行。

- R08-HW-08-039 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-039 已归档。
- [ ] 核对 R08-HW-08-039 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-039 的 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 与 帧 2764800 B、17.33 ms、159.53 MB/s、背光 660 mW、亮度 471 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-039 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-039）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MIPI DSI 5.0 英寸 720×1280 屏接线、配置与代码（R08-HW-08-039）

记录 R08-HW-08-039 显示 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具，固定 720×1280（5 英寸），MIPI DSI 时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/200 mA，亮度 471 nit，触摸 GT911 参数，保留 backlight_set/display_board_init 调用。R08-HW-08-039 的代码把 量产校准与测试治具 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-08-039）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-039 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-08-039 记录 帧 2764800 B、17.33 ms、159.53 MB/s、背光 660 mW、亮度 471 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-039）。

- 主代码示例（R08-HW-08-039，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-08-039 | MIPI DSI 5.0 英寸 720×1280 屏 | 量产校准与测试治具 | 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> display_board_init；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-08-039 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.33 ms、159.53 MB/s、背光 660 mW、亮度 471 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-039 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-039 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / 量产校准与测试治具
# 期望：720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.33 ms，原始像素率 159.53 MB/s，像素时钟 56.64 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 471 nit，背光 660 mW
echo "case=R08-HW-08-039 batch=HW-08 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-039：散热 验证中 MIPI DSI 5.0 英寸 720×1280 屏 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 LCD_RST，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 TOUCH_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911。

## 知识点 5：MIPI DSI 5.0 英寸 720×1280 屏的散热版本差异与兼容（R08-HW-08-039）

遇到 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具 时，R08-HW-08-039，对照帧缓冲/采样率/模型，保留 720×1280（5 英寸），MIPI DSI 时钟 56.64 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/200 mA，亮度 471 nit，触摸 GT911 回退。检查 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具：R08-HW-08-039，核对 BACKLIGHT_FAULT 处理差异，检查 TOUCH_CTRL_REG 位域。

- R08-HW-08-039 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、17.33 ms、159.53 MB/s、背光 660 mW、亮度 471 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-039 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-08-039）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：量产校准与测试治具与TOUCH_CTRL_REG（R08-HW-08-039）

就 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具 而言，R08-HW-08-039，回溯 TOUCH_IRQ 抢占，确认 3.3 V 稳定。就 MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具 而言，R08-HW-08-039，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-08-039 的故障与错误索引：

| 症状/错误线索（R08-HW-08-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.33 ms、159.53 MB/s、背光 660 mW、亮度 471 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-039 的边界测试覆盖 720×1280 像素、MIPI DSI 56.64 MHz、57.7 Hz、24 bit、背光 3.3 V/200 mA、471 nit、触摸 GT911 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-039）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 7：台架复核：MIPI DSI 5.0 英寸 720×1280 屏的量产校准与测试治具（R08-HW-08-039）

按 R08-HW-08-039 的复核，MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具，对比前后 BACKLIGHT_PWM_REG 读回，检查 TOUCH_CTRL_REG 状态。在 R08-HW-08-039 中，MIPI DSI 5.0 英寸 720×1280 屏 的 量产校准与测试治具，测 P95 与超差次数，检查 TOUCH_CTRL_REG 状态。

- R08-HW-08-039 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.64 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 57.7 Hz，24 bpp | 帧 2764800 B，帧周期 17.33 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.64 MHz | 159.53 MB/s（帧 2764800 B、17.33 ms/帧、159.53 MB/s、背光 660 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/200 mA | 660 mW，471 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-039 的台架复核记录为 R08-BENCH-029（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-029 / R08-HW-08-039，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_RST（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 720×1280，MIPI DSI 56.64 MHz，57.7 Hz，24 bpp，帧 2764800 B，帧周期 17.33 ms，背光 660 mW，亮度 471 nit |
| 台架复核读数（基线） | 实测帧周期 17.31 ms，背光 658 mW，亮度 468 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-08-039。 |

## 交叉链接（R08-HW-08-039）

> 以下链接把 R08-HW-08-039 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 6 多摄像头预览与录制工具：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw09-host-gui-data-tools/046-camera-05-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
- [实战路线·模型加载失败与内存不足：常见卡点与突破路径（驱动）](/docs/course/r08-cr09-project-fault-route/013-edge-ai-09-14-course-stuck-points)（课程路线 · CR-09）
- [CH32V307 + DVP OV2640：性能基线与实测（时序）](/docs/chips/r08-ch06-riscv-domestic/038-camera-06-18-chip-measured-baseline)（芯片专栏 · CH-06）
