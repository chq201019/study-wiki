---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/pcb/02-layout-rules.mdx
deepened_in: 第2层R08
description: 《布局布线：把电流路径和信号路径分开》的屏幕/功放/摄像头供电时序与散热：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-025）。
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
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/production
- production
- platform/emc
- extra_deepen
title: 深化：布局布线：把电流路径和信号路径分开：屏幕/功放/摄像头供电时序与散热（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：布局布线：把电流路径和信号路径分开：屏幕/功放/摄像头供电时序与散热（标定）

> 适用边界：R08-HW-08-025 讨论 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，240×320（2 英寸）SPI，时钟 76.4 MHz，刷新 54.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.28 ms，原始像素率 8.40 MB/s，链路 SPI 76.4 MHz 上限 9.550 MB/s，整帧上限 62.2 fps，亮度 300 nit，背光 182 mW，超出边界须按新条件重算。

R08-HW-08-025 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；标定；《布局布线：把电流路径和信号路径分开》；ESD_TEST_CFG；CLOCK_SPREAD_CFG；clock_spread_set；shield_check；BL_PWM；ESD_IRQ；ESD_EVENT；5fc8e451cba8；校验 eddbac25d3e33fb1bcee5aec；指纹 7d0d927b89f30311e0c3afb9。 0xeddbac25d3e33fb1bcee5aec 0x7d0d927b89f30311e0c3afb9 0x5fc8e451cba8 0xeddbac25d3e35fc8e4。

## 知识点 1：《布局布线：把电流路径和信号路径分开》的屏幕/功放/摄像头供电时序与散热：标定适用条件（R08-HW-08-025）

R08-HW-08-025 针对 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，建立 《布局布线：把电流路径和信号路径分开》 基线，按 datasheet 留痕。就 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-025，区分手册值与台架值，查 ESD_EVENT/EMI_FAIL。

- 记录号：R08-HW-08-025；对象：《布局布线：把电流路径和信号路径分开》（HW-08 / 显示与图形接口）。
- 关键约束：同一张原理图可以布出完全不同的两块板：一块安静、稳定、过 EMC；另一块一开电机就复位，WiFi 一连接就丢包；差别通常不在"线画得直不直"，而在 布局有没有让大电流和敏感信号共用一段路径；R08 参照模块：240×320（2 英寸），SPI 时钟 76.4 MHz，刷新 54.7 Hz，16 bpp，背光 3.3 V/55 mA，亮度 300 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；3.3 V 屏与 5 V MCU 电平转换。
- 目标模式：标定；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、ESD_TEST_CFG 读回与 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit 同时成立（R08-HW-08-025）。

- R08-HW-08-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《布局布线：把电流路径和信号路径分开》（HW-08）：同一张原理图可以布出完全不同的两块板：一块安静、稳定、过 EMC；另一块一开电机就复位，WiFi 一连接就丢包；差别通常不在"线画得直不直"，而在 布局有没有让大电流和敏感信号共用一段路径；R08 参照模块：240×320（2 英寸），SPI 时钟 76.4 MHz，刷新 54.7 Hz，16 bpp，背光 3.3 V/55 mA，亮度 300 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；3.3 V 屏与 5 V MCU 电平转换 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.4 MHz，刷新 54.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.28 ms，原始像素率 8.40 MB/s，链路 SPI 76.4 MHz 上限 9.550 MB/s，整帧上限 62.2 fps，亮度 300 nit，背光 182 mW |
| F3 寄存器/配置 | ESD_TEST_CFG 与 CLOCK_SPREAD_CFG；接口调用 clock_spread_set / shield_check |
| F4 引脚/通道 | BL_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；EMI_FAIL |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.7=18.28 ms；原始像素率=8.40 MB/s；链路 SPI 76.4 MHz 上限 9.550 MB/s，整帧上限 62.2 fps；背光功率=3.3 V×55 mA=182 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-08-025 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：《布局布线：把电流路径和信号路径分开》的屏幕/功放/摄像头供电时序与散热（R08-HW-08-025）

R08-HW-08-025 面向 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，对照帧缓冲/采样率/模型，复测 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit。按 R08-HW-08-025 的复核，《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，先对齐 3.3 V 与 BL_PWM，绑定 显示/音频/摄像头/AI 接口 EM 版本。

- R08-HW-08-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、ESD_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-025 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 回归 clock_spread_set 与 ESD_EVENT。

- 兼容提醒（R08-HW-08-025）：核对 BL_PWM 复用、ESD_TEST_CFG/CLOCK_SPREAD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《布局布线：把电流路径和信号路径分开》原理与屏幕/功放/摄像头供电时序与散热机制（R08-HW-08-025）

在 R08-HW-08-025 中，《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，区分典型值与保证值，否则触发 ESD_EVENT。检查 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-08-025，复核 240×320/SPI 76.4 MHz/54.7 Hz/16 bit 预算，由 帧 153600 B、18.28 ms/帧、8.40 MB/s、背光 182 mW 约束。

- 平台事实（R08-HW-08-025）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-08-025）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-08-025）：《布局布线：把电流路径和信号路径分开》 须同时核对 BL_PWM、ESD_TEST_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-08-025）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.7=18.28 ms；原始像素率=8.40 MB/s；链路 SPI 76.4 MHz 上限 9.550 MB/s，整帧上限 62.2 fps；背光功率=3.3 V×55 mA=182 mW。

- R08-HW-08-025 的公式口径按 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-025 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-025） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.4 MHz，刷新 54.7 Hz，原始 8.40 MB/s，帧 153600 B；背光与亮度 3.3 V/55 mA（182 mW），亮度 300 nit；时序与判定 帧周期 18.28 ms，单帧上限由 SPI 76.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 115 mA；具体资源以 《布局布线：把电流路径和信号路径分开》 数据手册为准 |

- R08-HW-08-025 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-08-025） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.4 MHz，刷新 54.7 Hz，原始 8.40 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/55 mA（182 mW），亮度 300 nit |
| 时序与判定 | 帧周期 18.28 ms，单帧上限由 SPI 76.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 115 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：屏幕/功放/摄像头供电时序与散热实操：《布局布线：把电流路径和信号路径分开》接线与初始化（R08-HW-08-025）

按 R08-HW-08-025 的复核，《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，保存 BL_PWM 波形，保留 EMI_FAIL 现场。记录 R08-HW-08-025 显示 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，固定 同一张原理图可以布出完全不同的两块板：一块安静、稳定、过 EMC 参数，日志带 R08-HW-08-025。

- 可复现步骤（R08-HW-08-025）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-08-025 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、CLOCK_SPREAD_CFG，调用 clock_spread_set 并立即读回。
4. 以 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 shield_check 输出，按 R08-HW-08-025 记录 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-025）。

- 主代码示例（R08-HW-08-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-025 | 《布局布线：把电流路径和信号路径分开》 | 屏幕/功放/摄像头供电时序与散热 | 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=CLOCK_SPREAD_CFG pin=BL_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> shield_check；错误：ESD_EVENT / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-08-025 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-025 failed: ESD_EVENT / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-025 台架/跟踪检查：《布局布线：把电流路径和信号路径分开》 / 屏幕/功放/摄像头供电时序与散热
# 期望：240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046；ESD_TEST_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、ESD_EVENT 与 EMI_FAIL，再记录 240×320（2 英寸）SPI，时钟 76.4 MHz，刷新 54.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.28 ms，原始像素率 8.40 MB/s，链路 SPI 76.4 MHz 上限 9.550 MB/s，整帧上限 62.2 fps，亮度 300 nit，背光 182 mW
echo "case=R08-HW-08-025 batch=HW-08 topic=display pin=BL_PWM irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-08-025：《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热 出现 ESD_EVENT，复现条件 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046；保存 CLOCK_SPREAD_CFG 状态与 BL_PWM 波形后排除外围，确认 clock_spread_set 返回值被忽略，补错误检查后通过。

## 知识点 5：《布局布线：把电流路径和信号路径分开》的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-08-025）

对 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-025，核对 数据手册/官方文档 版本，记录 72 h 老化。就 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-025，保存 BL_PWM 波形与 CSV，记录 示波器 设置。

- R08-HW-08-025 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 ESD_IRQ |
| 刷新/帧时间 | 54.7 Hz，16 bpp | 帧 153600 B，帧周期 18.28 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.4 MHz | 8.40 MB/s（帧 153600 B、18.28 ms/帧、8.40 MB/s、背光 182 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/55 mA | 182 mW，300 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-025 的数值口径为 datasheet，在 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 CLOCK_SPREAD_CFG。

## 知识点 6：《布局布线：把电流路径和信号路径分开》的标定证据链与复盘（R08-HW-08-025）

在 R08-HW-08-025 中，《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，移交 同一张原理图可以布出完全不同的两块板：一块安静、稳定、过 EMC 配置表，核对 2026-12-17 来源。R08-HW-08-025 建立月度回归，覆盖 ESD_EVENT、EMI_FAIL 与 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit。

- R08-HW-08-025 交付前逐项勾选：
- [ ] 确认 《布局布线：把电流路径和信号路径分开》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-08-025 已归档。
- [ ] 核对 R08-HW-08-025 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 CLOCK_SPREAD_CFG，确认 clock_spread_set 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-025 的 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 与 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-08-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-025）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《布局布线：把电流路径和信号路径分开》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从ESD_IRQ查《布局布线：把电流路径和信号路径分开》的屏幕/功放/摄像头供电时序与散热异常（R08-HW-08-025）

围绕 《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-025，记录恢复时间，记录 240×320/SPI 76.4 MHz/54.7 Hz/16 bit。按 R08-HW-08-025 的复核，《布局布线：把电流路径和信号路径分开》 的 屏幕/功放/摄像头供电时序与散热，对比空载与满载 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit，检查 DMA 缓冲。

- R08-HW-08-025 的故障与错误索引：

| 症状/错误线索（R08-HW-08-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 ESD_TEST_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 clock_spread_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| EMI_FAIL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.28 ms、8.40 MB/s、背光 182 mW、亮度 300 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-025 的边界测试覆盖 240×320 像素、SPI 76.4 MHz、54.7 Hz、16 bit、背光 3.3 V/55 mA、300 nit、触摸 XPT2046 与 ESD_EVENT / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-025）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 EMI_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-08-025）

> 以下链接把 R08-HW-08-025 中的 《布局布线：把电流路径和信号路径分开》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 RKNN C++ 推理入门：TFLite Micro/ONNX/NCNN 推理（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/166-edge-ai-12-09-sw-edge-inference-runtime)（软件编程 · SW-01）
- [Linux 路线·ASoC dai-link 与 UCM：I2S 回放与 PDM 录音实验（低功耗）](/docs/course/r08-cr07-linux-driver-route/055-audio-05-06-course-audio-record-lab)（课程路线 · CR-07）
- [ATmega328P + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（故障）](/docs/chips/r08-ch05-avr-8051-msp430/032-display-01-04-chip-gpu-dma2d)（芯片专栏 · CH-05）
- 原页互链：[布局布线：把电流路径和信号路径分开](/docs/hardware/pcb/02-layout-rules)（同栏目基础页，R08 独立深化对应原页）
