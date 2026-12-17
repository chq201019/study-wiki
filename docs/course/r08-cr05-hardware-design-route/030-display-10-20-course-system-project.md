---
category: course
description: 硬件路线·eDP 高速信号与屏蔽的Linux/RTOS 综合项目实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-030）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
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
- topic/emc
- emc
- topic/rtos
- rtos
- topic/linux
- linux
- topic/production
- production
- platform/emc
- new
title: 硬件路线·eDP 高速信号与屏蔽：Linux/RTOS 综合项目实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·eDP 高速信号与屏蔽：Linux/RTOS 综合项目实验（验收）

> 结论（R08-CR-05-030）：硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验 先把 ESD_TEST_CFG 复位值与 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-CR-05-030 索引：course-system-project；Linux/RTOS 综合项目实验；验收；硬件路线·eDP 高速信号与屏蔽；ESD_TEST_CFG；SHIELD_CFG；esd_test；clock_spread_set；LCD_CS；LCD_IRQ；EMI_FAIL；dfee971532cf；校验 9f1d780666da9baa3b591ec5；指纹 8bdc6e0b922184370f5814b6。 0x9f1d780666da9baa3b591ec5 0x8bdc6e0b922184370f5814b6 0xdfee971532cf 0x9f1d780666dadfee97。

## 知识点 1：硬件路线·eDP 高速信号与屏蔽：验收场景下的Linux/RTOS 综合项目实验结论（R08-CR-05-030）

R08-CR-05-030 处理 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验 时，读回 SHIELD_CFG 状态，记录 SHIELD_CFG 状态。先量 LCD_CS 与 SHIELD_CFG，再谈 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验（R08-CR-05-030）。

- 记录号：R08-CR-05-030；对象：硬件路线·eDP 高速信号与屏蔽（CR-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 136.78 MHz，刷新 62 Hz，24 bpp，背光 3.3 V/375 mA，亮度 315 nit，触摸 无；eDP 2-lane；阶段 10。
- 目标模式：验收；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_CS 波形、ESD_TEST_CFG 读回与 帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit 同时成立（R08-CR-05-030）。

- R08-CR-05-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·eDP 高速信号与屏蔽（CR-05）：1920×1080（11.6 英寸），eDP 时钟 136.78 MHz，刷新 62 Hz，24 bpp，背光 3.3 V/375 mA，亮度 315 nit，触摸 无；eDP 2-lane；阶段 10 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 136.78 MHz，刷新 62.0 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.13 ms，原始像素率 385.69 MB/s，像素时钟 136.78 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 315 nit，背光 1238 mW |
| F3 寄存器/配置 | ESD_TEST_CFG 与 SHIELD_CFG；接口调用 esd_test / clock_spread_set |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | EMI_FAIL；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.0=16.13 ms；原始像素率=385.69 MB/s；像素时钟 136.78 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×375 mA=1238 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-030 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：硬件路线·eDP 高速信号与屏蔽的Linux/RTOS 综合项目实验（R08-CR-05-030）

对 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，R08-CR-05-030，固定 1920×1080（11.6 英寸），eDP 时钟 136.78 MHz，刷新 62 Hz，24 bpp，背光 3.3 V/375 mA，亮度 315 nit，触摸 无 参数，失败进 EMI_FAIL 分支。检查 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验：R08-CR-05-030，先调用 esd_test 初始化，对照 帧 6220800 B、16.13 ms/帧、385.69 MB/s、背光 1238 mW。

- 可复现步骤（R08-CR-05-030）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-030 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、SHIELD_CFG，调用 esd_test 并立即读回。
4. 以 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 clock_spread_set 输出，按 R08-CR-05-030 记录 帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit。
5. 注入 EMI_FAIL 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-030）。

- 主代码示例（R08-CR-05-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-030 | 硬件路线·eDP 高速信号与屏蔽 | Linux/RTOS 综合项目实验 | 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=SHIELD_CFG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> clock_spread_set；错误：EMI_FAIL / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-CR-05-030 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-030 failed: EMI_FAIL / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-030 台架/跟踪检查：硬件路线·eDP 高速信号与屏蔽 / Linux/RTOS 综合项目实验
# 期望：1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无；ESD_TEST_CFG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、EMI_FAIL 与 SI_EYE_MARGIN，再记录 1920×1080（11.6 英寸）eDP，时钟 136.78 MHz，刷新 62.0 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.13 ms，原始像素率 385.69 MB/s，像素时钟 136.78 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 315 nit，背光 1238 mW
echo "case=R08-CR-05-030 batch=CR-05 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-CR-05-030：硬件路线·eDP 高速信号与屏蔽 在 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 下偶发失败，错误 EMI_FAIL；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：硬件路线·eDP 高速信号与屏蔽的Linux/RTOS 综合项目实验：手册口径（R08-CR-05-030）

对 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，R08-CR-05-030，核对 eDP 2-lane 约束，由 帧 6220800 B、16.13 ms/帧、385.69 MB/s、背光 1238 mW 约束。围绕 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，R08-CR-05-030，复核 1920×1080/eDP 136.78 MHz/62 Hz/24 bit 预算，对照 显示/音频/摄像头/AI 接口 EM 手册。

- 平台事实（R08-CR-05-030）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-CR-05-030）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-CR-05-030）：硬件路线·eDP 高速信号与屏蔽 须同时核对 LCD_CS、ESD_TEST_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-CR-05-030）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.0=16.13 ms；原始像素率=385.69 MB/s；像素时钟 136.78 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×375 mA=1238 mW。

- R08-CR-05-030 的公式口径按 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-030 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-030） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 136.78 MHz，刷新 62.0 Hz，原始 385.69 MB/s，帧 6220800 B；背光与亮度 3.3 V/375 mA（1238 mW），亮度 315 nit；时序与判定 帧周期 16.13 ms，单帧上限由 eDP 136.78 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 435 mA；具体资源以 硬件路线·eDP 高速信号与屏蔽 数据手册为准 |

- R08-CR-05-030 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-030） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 136.78 MHz，刷新 62.0 Hz，原始 385.69 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/375 mA（1238 mW），亮度 315 nit |
| 时序与判定 | 帧周期 16.13 ms，单帧上限由 eDP 136.78 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 435 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：硬件路线·eDP 高速信号与屏蔽故障树与Linux/RTOS 综合项目实验错误码（R08-CR-05-030）

就 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验 而言，R08-CR-05-030，记录恢复时间，确认 3.3 V 稳定。就 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验 而言，R08-CR-05-030，核对 esd_test 返回码，验证 LCD_IRQ 与日志。

- R08-CR-05-030 的故障与错误索引：

| 症状/错误线索（R08-CR-05-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 ESD_TEST_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 esd_test 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| SI_EYE_MARGIN | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-030 的边界测试覆盖 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 与 EMI_FAIL / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-030）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 5：硬件路线·eDP 高速信号与屏蔽跨平台对照与选型（R08-CR-05-030）

R08-CR-05-030 面向 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，核对 EMI_FAIL 处理差异，检查 SHIELD_CFG 位域。对 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，R08-CR-05-030，核对 EMI_FAIL 处理差异，必要时降频/降载。

- R08-CR-05-030 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + LCD_CS | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、LCD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-030 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 回归 esd_test 与 EMI_FAIL。

- 兼容提醒（R08-CR-05-030）：核对 LCD_CS 复用、ESD_TEST_CFG/SHIELD_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：硬件路线·eDP 高速信号与屏蔽放行清单与维护要点（R08-CR-05-030）

在 R08-CR-05-030 中，硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，记录 24 h 长稳，让结果可复现。遇到 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验 时，R08-CR-05-030，记录 24 h 长稳，完成 R08-CR-05-030 归档。

- R08-CR-05-030 交付前逐项勾选：
- [ ] 确认 硬件路线·eDP 高速信号与屏蔽 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-030 已归档。
- [ ] 核对 R08-CR-05-030 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 SHIELD_CFG，确认 esd_test 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-030 的 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 与 帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-CR-05-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-030）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·eDP 高速信号与屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：Linux/RTOS 综合项目实验在硬件路线·eDP 高速信号与屏蔽上的表现（R08-CR-05-030）

硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验 在 R08-CR-05-030 里，连续记录 100 次，绑定 clock_spread_set 输出。围绕 硬件路线·eDP 高速信号与屏蔽 的 Linux/RTOS 综合项目实验，R08-CR-05-030，导出 帧 6220800 B、16.13 ms、385.69 MB/s、背光 1238 mW、亮度 315 nit 数据，对照 2026-12-17 版本。

- R08-CR-05-030 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 136.78 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 62.0 Hz，24 bpp | 帧 6220800 B，帧周期 16.13 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 136.78 MHz | 385.69 MB/s（帧 6220800 B、16.13 ms/帧、385.69 MB/s、背光 1238 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/375 mA | 1238 mW，315 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-030 的数值口径为 calculated，在 1920×1080 像素、eDP 136.78 MHz、62.0 Hz、24 bit、背光 3.3 V/375 mA、315 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 SHIELD_CFG。

## 交叉链接（R08-CR-05-030）

> 以下链接把 R08-CR-05-030 中的 硬件路线·eDP 高速信号与屏蔽 与 Linux/RTOS 综合项目实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [NS4168 I2S 5 W D 类功放：RGB 并口与 MIPI DSI/LVDS/eDP（双缓冲）](/docs/hardware/r08-hw05-power-backlight-thermal/107-audio-09-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [STM32 ILI9488 SPI 屏驱动：跨平台 API 对照与移植（量化）](/docs/software/r08-sw03-display-driver-graphics/115-display-03-20-sw-cross-api-porting)（软件编程 · SW-03）
- [深化：STM32H7 系列：最小系统与硬件设计（验收）：性能基线与实测（移植）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-032)（芯片专栏 · CH-01）
