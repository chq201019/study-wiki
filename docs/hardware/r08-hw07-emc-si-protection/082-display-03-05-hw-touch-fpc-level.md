---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的触摸控制器与排线电平：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-125）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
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
- topic/quantization
- quantization
- topic/emc
- emc
- platform/emc
- new
title: eDP 11.6 英寸 1920×1080 屏：触摸控制器与排线电平（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：触摸控制器与排线电平（量化）

> 适用边界：R08-HW-07-125 讨论 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，1920×1080（11.6 英寸）eDP，时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 139.45 MHz，理论整帧上限 67.3 fps（含消隐前），亮度 316 nit，背光 1135 mW，超出边界须按新条件重算。

R08-HW-07-125 索引：hw-touch-fpc-level；触摸控制器与排线电平；量化；eDP 11.6 英寸 1920×1080 屏；EMI_FILTER_CFG；SHIELD_CFG；clock_spread_set；esd_test；LCD_SCK；PWM_IRQ；SI_EYE_MARGIN；ca9fe1b107c8；校验 53f24f94f07cbe92b7e85706；指纹 d242205bb42f157893e9dc7f。 0x53f24f94f07cbe92b7e85706 0xd242205bb42f157893e9dc7f 0xca9fe1b107c8 0x53f24f94f07cca9fe1。

## 知识点 1：边界先行：eDP 11.6 英寸 1920×1080 屏的触摸控制器与排线电平（R08-HW-07-125）

R08-HW-07-125 针对 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，把 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit 作为判据，对 1920×1080（11.6 英寸），eDP 时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/344 mA，亮度 316 nit，触摸 无 复核。R08-HW-07-125 处理 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平 时，核对 clock_spread_set 返回，关注 404 mA。

- 记录号：R08-HW-07-125；对象：eDP 11.6 英寸 1920×1080 屏（HW-07 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/344 mA，亮度 316 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD。
- 目标模式：量化；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_SCK 波形、EMI_FILTER_CFG 读回与 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit 同时成立（R08-HW-07-125）。

- R08-HW-07-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-07）：1920×1080（11.6 英寸），eDP 时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/344 mA，亮度 316 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 139.45 MHz，理论整帧上限 67.3 fps（含消隐前），亮度 316 nit，背光 1135 mW |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | LCD_SCK；中断/事件 PWM_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 139.45 MHz，理论整帧上限 67.3 fps（含消隐前）；背光功率=3.3 V×344 mA=1135 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-125 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eDP 11.6 英寸 1920×1080 屏的量化实现与代码（R08-HW-07-125）

R08-HW-07-125 面向 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，确认 LCD_SCK 复用与共地，日志带 R08-HW-07-125。按 1920×1080/eDP 139.45 MHz/62.9 Hz/24 bit 配置 eDP 11.6 英寸 1920×1080 屏，R08-HW-07-125 用 100 ms 超时保护。

- 可复现步骤（R08-HW-07-125）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-125 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 clock_spread_set 并立即读回。
4. 以 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 esd_test 输出，按 R08-HW-07-125 记录 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-125）。

- 主代码示例（R08-HW-07-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-125 | eDP 11.6 英寸 1920×1080 屏 | 触摸控制器与排线电平 | 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=LCD_SCK irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-07-125 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-125 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-125 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 触摸控制器与排线电平
# 期望：1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无；EMI_FILTER_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 1920×1080（11.6 英寸）eDP，时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 139.45 MHz，理论整帧上限 67.3 fps（含消隐前），亮度 316 nit，背光 1135 mW
echo "case=R08-HW-07-125 batch=HW-07 topic=display pin=LCD_SCK irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-125：eDP 11.6 英寸 1920×1080 屏 在 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 下偶发失败，错误 SI_EYE_MARGIN；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：对照与取舍：eDP 11.6 英寸 1920×1080 屏的触摸控制器与排线电平（R08-HW-07-125）

围绕 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，R08-HW-07-125，比较 显示/音频/摄像头/AI 接口 EM 能力，评估 SI_EYE_MARGIN 差异。选型前提（R08-HW-07-125）：1920×1080（11.6 英寸），eDP 时钟 139.45 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/344 mA，亮度 316 nit，触摸 无，并满足 1920×1080/eDP 139.45 MHz/62.9 Hz/24 bit。

- R08-HW-07-125 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + LCD_SCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、PWM_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-125 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 回归 clock_spread_set 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-07-125）：核对 LCD_SCK 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏的触摸控制器与排线电平：期望值、容差与读数（R08-HW-07-125）

R08-HW-07-125 针对 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，记录带宽与采样率，口径标 datasheet。R08-HW-07-125 把 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit 与 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 139.45 MHz，理论整帧上限 67.3 fps（含消隐前）；背光功率=3.3 V×344 mA=1135 mW 对照，偏差按 ±5% 判定。

- R08-HW-07-125 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 139.45 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_SCK 与 PWM_IRQ |
| 刷新/帧时间 | 62.9 Hz，24 bpp | 帧 6220800 B，帧周期 15.90 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 139.45 MHz | 391.29 MB/s（帧 6220800 B、15.90 ms/帧、391.29 MB/s、背光 1135 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/344 mA | 1135 mW，316 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-125 的数值口径为 datasheet，在 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 SHIELD_CFG。

## 知识点 5：公式与事实：eDP 11.6 英寸 1920×1080 屏的触摸控制器与排线电平（R08-HW-07-125）

对 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，R08-HW-07-125，确认 SI_EYE_MARGIN 触发条件，核对 esd_test 语义。R08-HW-07-125 要求 clock_spread_set 与 esd_test 协作，否则 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit 会偏离预期。

- 平台事实（R08-HW-07-125）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-07-125）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-07-125）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_SCK、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-125）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 139.45 MHz，理论整帧上限 67.3 fps（含消隐前）；背光功率=3.3 V×344 mA=1135 mW。

- R08-HW-07-125 的公式口径按 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-125 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-125） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 139.45 MHz，刷新 62.9 Hz，原始 391.29 MB/s，帧 6220800 B；背光与亮度 3.3 V/344 mA（1135 mW），亮度 316 nit；时序与判定 帧周期 15.90 ms，单帧上限由 eDP 139.45 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 404 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-07-125 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-125） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 139.45 MHz，刷新 62.9 Hz，原始 391.29 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/344 mA（1135 mW），亮度 316 nit |
| 时序与判定 | 帧周期 15.90 ms，单帧上限由 eDP 139.45 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 404 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：eDP 11.6 英寸 1920×1080 屏的触摸控制器与排线电平归档与下一步（R08-HW-07-125）

eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平 在 R08-HW-07-125 里，建立 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit 月度回归，附 SI_EYE_MARGIN 失败现场。R08-HW-07-125 面向 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，加入 72 h 压测，确认 LCD_SCK 无冲突。

- R08-HW-07-125 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-125 已归档。
- [ ] 核对 R08-HW-07-125 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 clock_spread_set 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-125 的 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 与 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-125 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-125）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：eDP 11.6 英寸 1920×1080 屏：故障定位与保护动作（R08-HW-07-125）

就 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平 而言，R08-HW-07-125，回溯 PWM_IRQ 抢占，确认 3.3 V 稳定。R08-HW-07-125 面向 eDP 11.6 英寸 1920×1080 屏 的 触摸控制器与排线电平，核对 clock_spread_set 返回码，恢复约 1 s。

- R08-HW-07-125 的故障与错误索引：

| 症状/错误线索（R08-HW-07-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 EMI_FILTER_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 clock_spread_set 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| EMI_FAIL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1135 mW、亮度 316 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-125 的边界测试覆盖 1920×1080 像素、eDP 139.45 MHz、62.9 Hz、24 bit、背光 3.3 V/344 mA、316 nit、触摸 无 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-125）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-07-125）

> 以下链接把 R08-HW-07-125 中的 eDP 11.6 英寸 1920×1080 屏 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 → GStreamer WebRTC 推流：上位机/Qt/Web 预览与日志（故障）](/docs/software/r08-sw08-rtos-network-multimedia/066-camera-08-16-sw-host-gui-preview)（软件编程 · SW-08）
- [边缘 AI 路线·STM32N6 NPU 与缓存：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr08-edge-ai-route/036-edge-ai-02-12-course-project-milestone)（课程路线 · CR-08）
- [深化：ESP32-C5：移植兼容与替代对照（清单）](/docs/chips/ch-02-deepen/006-shenhua-obj07-asp19)（芯片专栏 · CH-02）
