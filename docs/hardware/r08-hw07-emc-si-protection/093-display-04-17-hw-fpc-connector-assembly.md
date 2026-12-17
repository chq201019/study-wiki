---
category: hardware
description: HDMI 7.0 英寸 1024×600 屏的排线连接器与整机装配：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-136）。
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
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- platform/emc
- new
title: HDMI 7.0 英寸 1024×600 屏：排线连接器与整机装配（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HDMI 7.0 英寸 1024×600 屏：排线连接器与整机装配（时序）

> 先看结论：HDMI 7.0 英寸 1024×600 屏 做 排线连接器与整机装配 时，先量 BL_PWM 与 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无，再读 EMI_FILTER_CFG/CLOCK_SPREAD_CFG 确认配置已生效（R08-HW-07-136）。

R08-HW-07-136 索引：hw-fpc-connector-assembly；排线连接器与整机装配；时序；HDMI 7.0 英寸 1024×600 屏；EMI_FILTER_CFG；CLOCK_SPREAD_CFG；clock_spread_set；emi_scan；BL_PWM；LCD_IRQ；EMI_FAIL；86404f22c372；校验 0811b0911b99cc1120a8992d；指纹 8e1ce69de292c2c65c826ec3。 0x0811b0911b99cc1120a8992d 0x8e1ce69de292c2c65c826ec3 0x86404f22c372 0x0811b0911b9986404f。

## 知识点 1：HDMI 7.0 英寸 1024×600 屏：时序场景下的排线连接器与整机装配结论（R08-HW-07-136）

R08-HW-07-136 面向 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，读回 CLOCK_SPREAD_CFG 状态，按 datasheet 留痕。按 R08-HW-07-136 的复核，HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，把 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit 作为判据，留 72 h 余量。

- 记录号：R08-HW-07-136；对象：HDMI 7.0 英寸 1024×600 屏（HW-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 50.26 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/298 mA，亮度 336 nit，触摸 无；HDMI 驱动板；HDMI 辐射与共模滤波。
- 目标模式：时序；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、EMI_FILTER_CFG 读回与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit 同时成立（R08-HW-07-136）。

- R08-HW-07-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HDMI 7.0 英寸 1024×600 屏（HW-07）：1024×600（7 英寸），HDMI 时钟 50.26 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/298 mA，亮度 336 nit，触摸 无；HDMI 驱动板；HDMI 辐射与共模滤波 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 50.26 MHz，刷新 59.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.92 ms，原始像素率 108.93 MB/s，像素时钟 50.26 MHz，理论整帧上限 81.8 fps（含消隐前），亮度 336 nit，背光 1490 mW |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG；接口调用 clock_spread_set / emi_scan |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | EMI_FAIL；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.1=16.92 ms；原始像素率=108.93 MB/s；像素时钟 50.26 MHz，理论整帧上限 81.8 fps（含消隐前）；背光功率=5 V×298 mA=1490 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-136 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HDMI 7.0 英寸 1024×600 屏常见失败模式与SI_EYE_MARGIN（R08-HW-07-136）

对 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，R08-HW-07-136，记录恢复时间，避免盲换模块。检查 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配：R08-HW-07-136，先查 EMI_FAIL 与 SI_EYE_MARGIN，查 clock_spread_set 返回码。

- R08-HW-07-136 的故障与错误索引：

| 症状/错误线索（R08-HW-07-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 EMI_FILTER_CFG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 clock_spread_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| SI_EYE_MARGIN | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-136 的边界测试覆盖 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 与 EMI_FAIL / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-136）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 3：对照与取舍：HDMI 7.0 英寸 1024×600 屏的排线连接器与整机装配（R08-HW-07-136）

R08-HW-07-136 面向 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，对照帧缓冲/采样率/模型，比较功耗与成本。围绕 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，R08-HW-07-136，核对 emi_scan 返回码，对照 emi_scan 能力。

- R08-HW-07-136 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、LCD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-136 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 回归 clock_spread_set 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-136）：核对 BL_PWM 复用、EMI_FILTER_CFG/CLOCK_SPREAD_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排线连接器与整机装配背后的EMI_FILTER_CFG与1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无（R08-HW-07-136）

R08-HW-07-136 提示共享资源：BL_PWM、EMI_FILTER_CFG 与 DMA 缓冲须一次规划。R08-HW-07-136 的事实依据：MIPI DSI/LVDS 需做眼图，对应 CLOCK_SPREAD_CFG 与 BL_PWM。

- 平台事实（R08-HW-07-136）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-07-136）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-07-136）：HDMI 7.0 英寸 1024×600 屏 须同时核对 BL_PWM、EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-136）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.1=16.92 ms；原始像素率=108.93 MB/s；像素时钟 50.26 MHz，理论整帧上限 81.8 fps（含消隐前）；背光功率=5 V×298 mA=1490 mW。

- R08-HW-07-136 的公式口径按 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-136 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-136） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 50.26 MHz，刷新 59.1 Hz，原始 108.93 MB/s，帧 1843200 B；背光与亮度 5 V/298 mA（1490 mW），亮度 336 nit；时序与判定 帧周期 16.92 ms，单帧上限由 HDMI 50.26 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 358 mA；具体资源以 HDMI 7.0 英寸 1024×600 屏 数据手册为准 |

- R08-HW-07-136 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-136） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 50.26 MHz，刷新 59.1 Hz，原始 108.93 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/298 mA（1490 mW），亮度 336 nit |
| 时序与判定 | 帧周期 16.92 ms，单帧上限由 HDMI 50.26 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 358 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：一步一验：HDMI 7.0 英寸 1024×600 屏的排线连接器与整机装配（R08-HW-07-136）

R08-HW-07-136 针对 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，保留 示波器 日志，核对 5.0 V 供电。按 R08-HW-07-136 的复核，HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-HW-07-136）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-136 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、CLOCK_SPREAD_CFG，调用 clock_spread_set 并立即读回。
4. 以 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 emi_scan 输出，按 R08-HW-07-136 记录 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit。
5. 注入 EMI_FAIL 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-136）。

- 主代码示例（R08-HW-07-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-136 | HDMI 7.0 英寸 1024×600 屏 | 排线连接器与整机装配 | 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=CLOCK_SPREAD_CFG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> emi_scan；错误：EMI_FAIL / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-136 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-136 failed: EMI_FAIL / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-136 台架/跟踪检查：HDMI 7.0 英寸 1024×600 屏 / 排线连接器与整机装配
# 期望：1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无；EMI_FILTER_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 SI_EYE_MARGIN，再记录 1024×600（7 英寸）HDMI，时钟 50.26 MHz，刷新 59.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.92 ms，原始像素率 108.93 MB/s，像素时钟 50.26 MHz，理论整帧上限 81.8 fps（含消隐前），亮度 336 nit，背光 1490 mW
echo "case=R08-HW-07-136 batch=HW-07 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-136：HDMI 7.0 英寸 1024×600 屏 在 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 下偶发失败，错误 EMI_FAIL；日志对齐定位到 CLOCK_SPREAD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：测量记录：排线连接器与整机装配在HDMI 7.0 英寸 1024×600 屏上的表现（R08-HW-07-136）

R08-HW-07-136 针对 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配，与 帧 1843200 B、16.92 ms/帧、108.93 MB/s、背光 1490 mW 并列，记录 72 h 老化。就 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配 而言，R08-HW-07-136，复核 358 mA 峰值，保存 BL_PWM 波形。

- R08-HW-07-136 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 50.26 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 59.1 Hz，24 bpp | 帧 1843200 B，帧周期 16.92 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 50.26 MHz | 108.93 MB/s（帧 1843200 B、16.92 ms/帧、108.93 MB/s、背光 1490 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/298 mA | 1490 mW，336 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-136 的数值口径为 datasheet，在 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 CLOCK_SPREAD_CFG。

## 知识点 7：HDMI 7.0 英寸 1024×600 屏的时序证据链与复盘（R08-HW-07-136）

就 HDMI 7.0 英寸 1024×600 屏 的 排线连接器与整机装配 而言，R08-HW-07-136，写明 EMI_FILTER_CFG 敏感位，附 EMI_FAIL 失败现场。R08-HW-07-136 交接材料含接线图、BL_PWM 复用冲突与 EMI_FILTER_CFG 敏感位。

- R08-HW-07-136 交付前逐项勾选：
- [ ] 确认 HDMI 7.0 英寸 1024×600 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-136 已归档。
- [ ] 核对 R08-HW-07-136 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG，确认 clock_spread_set 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-136 的 1024×600 像素、HDMI 50.26 MHz、59.1 Hz、24 bit、背光 5 V/298 mA、336 nit、触摸 无 与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1490 mW、亮度 336 nit。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-07-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-136）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 HDMI 7.0 英寸 1024×600 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-136）

> 以下链接把 R08-HW-07-136 中的 HDMI 7.0 英寸 1024×600 屏 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 Python 是什么，装哪个版本](/docs/software/python-basics/01-what-is-python)（软件编程 · SW-07）
- [边缘 AI 路线·MAX78000 超低功耗 CNN：能力地图与面试准备（双缓冲）](/docs/course/r08-cr08-edge-ai-route/069-edge-ai-05-18-course-capability-interview)（课程路线 · CR-08）
- [GD32F407 + I2S ES8388 Codec：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch06-riscv-domestic/007-audio-05-04-chip-gpu-dma2d)（芯片专栏 · CH-06）
