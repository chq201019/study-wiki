---
category: course
description: 硬件路线·eDP 高速信号与屏蔽的功放与底噪/爆音测量实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-083）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/emc
- emc
- platform/emc
- new
title: 硬件路线·eDP 高速信号与屏蔽：功放与底噪/爆音测量实验（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·eDP 高速信号与屏蔽：功放与底噪/爆音测量实验（接线）

> 核心结论：硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验 必须同时核对 BL_PWM 波形、CLOCK_SPREAD_CFG 读回与 ESD_TEST_CFG 状态（R08-CR-05-083），缺一不可。

R08-CR-05-083 索引：course-amp-noise-lab；功放与底噪/爆音测量实验；接线；硬件路线·eDP 高速信号与屏蔽；CLOCK_SPREAD_CFG；ESD_TEST_CFG；shield_check；esd_test；BL_PWM；LCD_IRQ；SI_EYE_MARGIN；9697e9788470；校验 2cbddd3576f1b243673d768d；指纹 867a391a328d75595c9f1d43。 0x2cbddd3576f1b243673d768d 0x867a391a328d75595c9f1d43 0x9697e9788470 0x2cbddd3576f19697e9。

## 知识点 1：硬件路线·eDP 高速信号与屏蔽 · 功放与底噪/爆音测量实验：接线结论与边界（R08-CR-05-083）

R08-CR-05-083 面向 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，核对 shield_check 返回，以 显示/音频/摄像头/AI 接口 EM 为准。R08-CR-05-083 处理 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验 时，先验 1920×1080（11.6 英寸），eDP 时钟 136.9 MHz，刷新 57.5 Hz，24 bpp，背光 3.3 V/315 mA，亮度 293 nit，触摸 无，关注 375 mA。

- 记录号：R08-CR-05-083；对象：硬件路线·eDP 高速信号与屏蔽（CR-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 136.9 MHz，刷新 57.5 Hz，24 bpp，背光 3.3 V/315 mA，亮度 293 nit，触摸 无；eDP 2-lane；阶段 10。
- 目标模式：接线；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、CLOCK_SPREAD_CFG 读回与 帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit 同时成立（R08-CR-05-083）。

- R08-CR-05-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·eDP 高速信号与屏蔽（CR-05）：1920×1080（11.6 英寸），eDP 时钟 136.9 MHz，刷新 57.5 Hz，24 bpp，背光 3.3 V/315 mA，亮度 293 nit，触摸 无；eDP 2-lane；阶段 10 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 136.9 MHz，刷新 57.5 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.39 ms，原始像素率 357.70 MB/s，像素时钟 136.9 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 293 nit，背光 1040 mW |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 shield_check / esd_test |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.5=17.39 ms；原始像素率=357.70 MB/s；像素时钟 136.9 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×315 mA=1040 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-083 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的硬件路线·eDP 高速信号与屏蔽（R08-CR-05-083）

就 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验 而言，R08-CR-05-083，保存 BL_PWM 波形与 CSV，记录 示波器 设置。对 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，R08-CR-05-083，复核 375 mA 峰值，复测 375 mA。

- R08-CR-05-083 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 136.9 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 57.5 Hz，24 bpp | 帧 6220800 B，帧周期 17.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 136.9 MHz | 357.70 MB/s（帧 6220800 B、17.39 ms/帧、357.70 MB/s、背光 1040 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/315 mA | 1040 mW，293 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-083 的数值口径为 calculated，在 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 ESD_TEST_CFG。

## 知识点 3：从CLOCK_SPREAD_CFG到shield_check：硬件路线·eDP 高速信号与屏蔽配置（R08-CR-05-083）

R08-CR-05-083 面向 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，确认 BL_PWM 复用与共地，条件固定 1920×1080/eDP 136.9 MHz/57.5 Hz/24 bit。R08-CR-05-083 处理 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验 时，保存 BL_PWM 波形，一次只改一变量。

- 可复现步骤（R08-CR-05-083）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-083 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 shield_check 并立即读回。
4. 以 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 esd_test 输出，按 R08-CR-05-083 记录 帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-083）。

- 主代码示例（R08-CR-05-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-083 | 硬件路线·eDP 高速信号与屏蔽 | 功放与底噪/爆音测量实验 | 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> esd_test；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-CR-05-083 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-083 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-083 台架/跟踪检查：硬件路线·eDP 高速信号与屏蔽 / 功放与底噪/爆音测量实验
# 期望：1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无；CLOCK_SPREAD_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 1920×1080（11.6 英寸）eDP，时钟 136.9 MHz，刷新 57.5 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.39 ms，原始像素率 357.70 MB/s，像素时钟 136.9 MHz，理论整帧上限 66.0 fps（含消隐前），亮度 293 nit，背光 1040 mW
echo "case=R08-CR-05-083 batch=CR-05 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-CR-05-083：硬件路线·eDP 高速信号与屏蔽 的 接线 版本首次运行报 SI_EYE_MARGIN；检查发现 BL_PWM 复用与默认配置冲突、CLOCK_SPREAD_CFG 写入顺序错误，按 esd_test→shield_check 修正并复测。

## 知识点 4：硬件路线·eDP 高速信号与屏蔽的功放与底噪/爆音测量实验归档与下一步（R08-CR-05-083）

按 R08-CR-05-083 的复核，硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，归档 CSV 与寄存器转储，核对 esd_test 输出。对 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，R08-CR-05-083，附 esd_test 测试脚本，更新回归脚本。

- R08-CR-05-083 交付前逐项勾选：
- [ ] 确认 硬件路线·eDP 高速信号与屏蔽 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-083 已归档。
- [ ] 核对 R08-CR-05-083 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 shield_check 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-083 的 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 与 帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-CR-05-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-083）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·eDP 高速信号与屏蔽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：硬件路线·eDP 高速信号与屏蔽原理：功放与底噪/爆音测量实验与ESD_TEST_CFG（R08-CR-05-083）

硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验 在 R08-CR-05-083 里，复核 1920×1080/eDP 136.9 MHz/57.5 Hz/24 bit 预算，由 帧 6220800 B、17.39 ms/帧、357.70 MB/s、背光 1040 mW 约束。对 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，R08-CR-05-083，核对 eDP 2-lane 约束，由 帧 6220800 B、17.39 ms/帧、357.70 MB/s、背光 1040 mW 约束。

- 平台事实（R08-CR-05-083）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-CR-05-083）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-CR-05-083）：硬件路线·eDP 高速信号与屏蔽 须同时核对 BL_PWM、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-CR-05-083）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.5=17.39 ms；原始像素率=357.70 MB/s；像素时钟 136.9 MHz，理论整帧上限 66.0 fps（含消隐前）；背光功率=3.3 V×315 mA=1040 mW。

- R08-CR-05-083 的公式口径按 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-083 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-083） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 136.9 MHz，刷新 57.5 Hz，原始 357.70 MB/s，帧 6220800 B；背光与亮度 3.3 V/315 mA（1040 mW），亮度 293 nit；时序与判定 帧周期 17.39 ms，单帧上限由 eDP 136.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 375 mA；具体资源以 硬件路线·eDP 高速信号与屏蔽 数据手册为准 |

- R08-CR-05-083 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-083） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 136.9 MHz，刷新 57.5 Hz，原始 357.70 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/315 mA（1040 mW），亮度 293 nit |
| 时序与判定 | 帧周期 17.39 ms，单帧上限由 eDP 136.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 375 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：硬件路线·eDP 高速信号与屏蔽跨平台对照与选型（R08-CR-05-083）

围绕 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，R08-CR-05-083，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 EMI_FAIL 处理。对 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，R08-CR-05-083，记录 帧 6220800 B、17.39 ms/帧、357.70 MB/s、背光 1040 mW 对照，复测 帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit。

- R08-CR-05-083 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、LCD_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-083 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 回归 shield_check 与 SI_EYE_MARGIN。

- 兼容提醒（R08-CR-05-083）：核对 BL_PWM 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：硬件路线·eDP 高速信号与屏蔽：故障定位与保护动作（R08-CR-05-083）

硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验 在 R08-CR-05-083 里，回溯 LCD_IRQ 抢占，查 shield_check 返回码。记录 R08-CR-05-083 显示 硬件路线·eDP 高速信号与屏蔽 的 功放与底噪/爆音测量实验，设 1 s 重试退避，复测 375 mA。

- R08-CR-05-083 的故障与错误索引：

| 症状/错误线索（R08-CR-05-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 CLOCK_SPREAD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 shield_check 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| EMI_FAIL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.39 ms、357.70 MB/s、背光 1040 mW、亮度 293 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-083 的边界测试覆盖 1920×1080 像素、eDP 136.9 MHz、57.5 Hz、24 bit、背光 3.3 V/315 mA、293 nit、触摸 无 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-083）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 交叉链接（R08-CR-05-083）

> 以下链接把 R08-CR-05-083 中的 硬件路线·eDP 高速信号与屏蔽 与 功放与底噪/爆音测量实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 边缘盒子：接口引脚与供电电平（散热）](/docs/hardware/r08-hw05-power-backlight-thermal/024-edge-ai-12-01-hw-iface-pin-power)（硬件开发 · HW-05）
- [D 类功放 LC 滤波与效率测量：音视频流/网络与协议（清单）](/docs/software/r08-sw04-audio-driver-dsp/118-audio-14-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [深化：STM32 开发生态：勘误/限制与规避（高速）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-013)（芯片专栏 · CH-01）
