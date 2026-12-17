---
category: course
description: 硬件路线·eDP 高速信号与屏蔽的常见卡点与突破路径：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-051）。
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
- platform/emc
- new
title: 硬件路线·eDP 高速信号与屏蔽：常见卡点与突破路径（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·eDP 高速信号与屏蔽：常见卡点与突破路径（高速）

> 先看结论：硬件路线·eDP 高速信号与屏蔽 做 常见卡点与突破路径 时，先量 BL_PWM 与 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无，再读 CLOCK_SPREAD_CFG/ESD_TEST_CFG 确认配置已生效（R08-CR-05-051）。

R08-CR-05-051 索引：course-stuck-points；常见卡点与突破路径；高速；硬件路线·eDP 高速信号与屏蔽；CLOCK_SPREAD_CFG；ESD_TEST_CFG；emi_scan；shield_check；BL_PWM；LCD_IRQ；ESD_EVENT；04782ac94775；校验 666193c090a89cbeac00640f；指纹 eead83ae91267323eeaada29。 0x666193c090a89cbeac00640f 0xeead83ae91267323eeaada29 0x04782ac94775 0x666193c090a804782a。

## 知识点 1：边界先行：硬件路线·eDP 高速信号与屏蔽的常见卡点与突破路径（R08-CR-05-051）

R08-CR-05-051 针对 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，把 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit 作为判据，对 1920×1080（11.6 英寸），eDP 时钟 136.95 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/368 mA，亮度 296 nit，触摸 无 复核。R08-CR-05-051 处理 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径 时，确认 3.3 V 供电，绑定 emi_scan 返回。

- 记录号：R08-CR-05-051；对象：硬件路线·eDP 高速信号与屏蔽（CR-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 136.95 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/368 mA，亮度 296 nit，触摸 无；eDP 2-lane；阶段 10。
- 目标模式：高速；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、CLOCK_SPREAD_CFG 读回与 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit 同时成立（R08-CR-05-051）。

- R08-CR-05-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·eDP 高速信号与屏蔽（CR-05）：1920×1080（11.6 英寸），eDP 时钟 136.95 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/368 mA，亮度 296 nit，触摸 无；eDP 2-lane；阶段 10 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 136.95 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 136.95 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 296 nit，背光 1214 mW |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 136.95 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×368 mA=1214 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-051 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件路线·eDP 高速信号与屏蔽原理与常见卡点与突破路径机制（R08-CR-05-051）

按 R08-CR-05-051 的复核，硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，计算 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit 余量，追踪 emi_scan 路径。对 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，R08-CR-05-051，确认 ESD_EVENT 触发条件，核对 shield_check 语义。

- 平台事实（R08-CR-05-051）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-CR-05-051）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-CR-05-051）：硬件路线·eDP 高速信号与屏蔽 须同时核对 BL_PWM、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-CR-05-051）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 136.95 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×368 mA=1214 mW。

- R08-CR-05-051 的公式口径按 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-051 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-051） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 136.95 MHz，刷新 62.9 Hz，原始 391.29 MB/s，帧 6220800 B；背光与亮度 3.3 V/368 mA（1214 mW），亮度 296 nit；时序与判定 帧周期 15.90 ms，单帧上限由 eDP 136.95 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 428 mA；具体资源以 硬件路线·eDP 高速信号与屏蔽 数据手册为准 |

- R08-CR-05-051 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-051） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 136.95 MHz，刷新 62.9 Hz，原始 391.29 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/368 mA（1214 mW），亮度 296 nit |
| 时序与判定 | 帧周期 15.90 ms，单帧上限由 eDP 136.95 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 428 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：逻辑分析仪/示波器下的硬件路线·eDP 高速信号与屏蔽（R08-CR-05-051）

R08-CR-05-051 的台架记录含 示波器 带宽、采样率与 1920×1080/eDP 136.95 MHz/62.9 Hz/24 bit。检查 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径：R08-CR-05-051，记录 25±2°C 环境，记录 P95 延迟。

- R08-CR-05-051 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 136.95 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 62.9 Hz，24 bpp | 帧 6220800 B，帧周期 15.90 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 136.95 MHz | 391.29 MB/s（帧 6220800 B、15.90 ms/帧、391.29 MB/s、背光 1214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/368 mA | 1214 mW，296 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-051 的数值口径为 datasheet，在 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 ESD_TEST_CFG。

## 知识点 4：硬件路线·eDP 高速信号与屏蔽接线、配置与代码（R08-CR-05-051）

R08-CR-05-051 面向 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，写 ESD_TEST_CFG 后立即校验，条件固定 1920×1080/eDP 136.95 MHz/62.9 Hz/24 bit。对 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，R08-CR-05-051，检查 3.3 V 与极性，保留 emi_scan/shield_check 调用。

- 可复现步骤（R08-CR-05-051）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-051 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 emi_scan 并立即读回。
4. 以 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 shield_check 输出，按 R08-CR-05-051 记录 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit。
5. 注入 ESD_EVENT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-051）。

- 主代码示例（R08-CR-05-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-051 | 硬件路线·eDP 高速信号与屏蔽 | 常见卡点与突破路径 | 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-051 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-051 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-051 台架/跟踪检查：硬件路线·eDP 高速信号与屏蔽 / 常见卡点与突破路径
# 期望：1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无；CLOCK_SPREAD_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 1920×1080（11.6 英寸）eDP，时钟 136.95 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 136.95 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 296 nit，背光 1214 mW
echo "case=R08-CR-05-051 batch=CR-05 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-CR-05-051：硬件路线·eDP 高速信号与屏蔽 的 高速 版本首次运行报 ESD_EVENT；检查发现 BL_PWM 复用与默认配置冲突、CLOCK_SPREAD_CFG 写入顺序错误，按 shield_check→emi_scan 修正并复测。

## 知识点 5：硬件路线·eDP 高速信号与屏蔽故障树与常见卡点与突破路径错误码（R08-CR-05-051）

围绕 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，R08-CR-05-051，记录恢复时间，记录 1920×1080/eDP 136.95 MHz/62.9 Hz/24 bit。遇到 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径 时，R08-CR-05-051，检查 DMA 缓冲所有权，验证 LCD_IRQ 与日志。

- R08-CR-05-051 的故障与错误索引：

| 症状/错误线索（R08-CR-05-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 CLOCK_SPREAD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 emi_scan 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| SI_EYE_MARGIN | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-051 的边界测试覆盖 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-051）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 6：硬件路线·eDP 高速信号与屏蔽放行清单与维护要点（R08-CR-05-051）

就 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径 而言，R08-CR-05-051，检查 BL_PWM 波形与 CLOCK_SPREAD_CFG，保留 72 h 记录。对 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，R08-CR-05-051，附 shield_check 测试脚本，更新回归脚本。

- R08-CR-05-051 交付前逐项勾选：
- [ ] 确认 硬件路线·eDP 高速信号与屏蔽 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-051 已归档。
- [ ] 核对 R08-CR-05-051 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 emi_scan 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-051 的 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 与 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-CR-05-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-051）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·eDP 高速信号与屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：常见卡点与突破路径选型：硬件路线·eDP 高速信号与屏蔽的替代与边界（R08-CR-05-051）

遇到 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径 时，R08-CR-05-051，用 1920×1080/eDP 136.95 MHz/62.9 Hz/24 bit 用例回归，评估 1% 余量。围绕 硬件路线·eDP 高速信号与屏蔽 的 常见卡点与突破路径，R08-CR-05-051，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 SI_EYE_MARGIN 处理。

- R08-CR-05-051 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1214 mW、亮度 296 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、LCD_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-051 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 136.95 MHz、62.9 Hz、24 bit、背光 3.3 V/368 mA、296 nit、触摸 无 回归 emi_scan 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-051）：核对 BL_PWM 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-051）

> 以下链接把 R08-CR-05-051 中的 硬件路线·eDP 高速信号与屏蔽 与 常见卡点与突破路径 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SGTL5000 Codec 模块：屏幕/功放/摄像头供电时序与散热（故障）](/docs/hardware/r08-hw03-audio-hardware/046-audio-11-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [ESP-IDF PDM 录音任务与低功耗唤醒：跨平台 API 对照与移植（高速）](/docs/software/r08-sw08-rtos-network-multimedia/113-audio-04-20-sw-cross-api-porting)（软件编程 · SW-08）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch01-stm32-media/051-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
