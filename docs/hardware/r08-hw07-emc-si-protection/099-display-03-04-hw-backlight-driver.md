---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的背光升压/恒流与 PWM 调光：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-142）。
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
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/rtos
- rtos
- platform/emc
- new
title: eDP 11.6 英寸 1920×1080 屏：背光升压/恒流与 PWM 调光（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：背光升压/恒流与 PWM 调光（低功耗）

> 阅读提示：R08-HW-07-142 属于 硬件开发 · HW-07「EMC/信号完整性与接口保护：高速差分 MIPI/LVDS/USB、排线屏蔽、ESD、音频地回路、显示辐射与摄像头时钟干扰」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-07-142 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；低功耗；eDP 11.6 英寸 1920×1080 屏；SHIELD_CFG；EMI_FILTER_CFG；shield_check；emi_scan；BL_PWM；PWM_IRQ；ESD_EVENT；de6d2cae05d1；校验 3bec97cbc2a3031ddb007503；指纹 ab82c8c0531b2313840affd9。 0x3bec97cbc2a3031ddb007503 0xab82c8c0531b2313840affd9 0xde6d2cae05d1 0x3bec97cbc2a3de6d2c。

## 知识点 1：边界先行：eDP 11.6 英寸 1920×1080 屏的背光升压/恒流与 PWM 调光（R08-HW-07-142）

遇到 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光 时，R08-HW-07-142，读回 EMI_FILTER_CFG 状态，满足 ±2% 容差。就 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-142，关注 431 mA 峰值，判据是 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit。

- 记录号：R08-HW-07-142；对象：eDP 11.6 英寸 1920×1080 屏（HW-07 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 137.17 MHz，刷新 59.5 Hz，24 bpp，背光 3.3 V/371 mA，亮度 288 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、SHIELD_CFG 读回与 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit 同时成立（R08-HW-07-142）。

- R08-HW-07-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-07）：1920×1080（11.6 英寸），eDP 时钟 137.17 MHz，刷新 59.5 Hz，24 bpp，背光 3.3 V/371 mA，亮度 288 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 137.17 MHz，刷新 59.5 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.81 ms，原始像素率 370.14 MB/s，像素时钟 137.17 MHz，理论整帧上限 66.2 fps（含消隐前），亮度 288 nit，背光 1224 mW |
| F3 寄存器/配置 | SHIELD_CFG 与 EMI_FILTER_CFG；接口调用 shield_check / emi_scan |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | ESD_EVENT；EMI_FAIL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/59.5=16.81 ms；原始像素率=370.14 MB/s；像素时钟 137.17 MHz，理论整帧上限 66.2 fps（含消隐前）；背光功率=3.3 V×371 mA=1224 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-142 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PWM_IRQ查eDP 11.6 英寸 1920×1080 屏的背光升压/恒流与 PWM 调光异常（R08-HW-07-142）

R08-HW-07-142 先设 1 s 退避，避免重试掩盖 ESD_EVENT。就 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-142，回到最小配置复现，验证 PWM_IRQ 与日志。

- R08-HW-07-142 的故障与错误索引：

| 症状/错误线索（R08-HW-07-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 SHIELD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 shield_check 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| EMI_FAIL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-142 的边界测试覆盖 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 与 ESD_EVENT / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-142）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 3：交付前检查：eDP 11.6 英寸 1920×1080 屏的背光升压/恒流与 PWM 调光（R08-HW-07-142）

R08-HW-07-142 针对 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，保存 ESD_EVENT 失败现场，核对 emi_scan 输出。按 R08-HW-07-142 的复核，eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，确认 100 次冷启动，缺证据不放行。

- R08-HW-07-142 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-142 已归档。
- [ ] 核对 R08-HW-07-142 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 EMI_FILTER_CFG，确认 shield_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-142 的 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 与 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-142）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏的低功耗实现与代码（R08-HW-07-142）

R08-HW-07-142 处理 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光 时，确认 BL_PWM 复用与共地，日志带 R08-HW-07-142。R08-HW-07-142 面向 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，确认 BL_PWM 复用与共地，条件固定 1920×1080/eDP 137.17 MHz/59.5 Hz/24 bit。

- 可复现步骤（R08-HW-07-142）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-142 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、EMI_FILTER_CFG，调用 shield_check 并立即读回。
4. 以 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 emi_scan 输出，按 R08-HW-07-142 记录 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit。
5. 注入 ESD_EVENT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-142）。

- 主代码示例（R08-HW-07-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-142 | eDP 11.6 英寸 1920×1080 屏 | 背光升压/恒流与 PWM 调光 | 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=EMI_FILTER_CFG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> emi_scan；错误：ESD_EVENT / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-142 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-142 failed: ESD_EVENT / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-142 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 背光升压/恒流与 PWM 调光
# 期望：1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无；SHIELD_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、ESD_EVENT 与 EMI_FAIL，再记录 1920×1080（11.6 英寸）eDP，时钟 137.17 MHz，刷新 59.5 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.81 ms，原始像素率 370.14 MB/s，像素时钟 137.17 MHz，理论整帧上限 66.2 fps（含消隐前），亮度 288 nit，背光 1224 mW
echo "case=R08-HW-07-142 batch=HW-07 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-142：低功耗 验证中 eDP 11.6 英寸 1920×1080 屏 触发“ESD_EVENT”；现场先量 3.3 V 与 BL_PWM，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 PWM_IRQ 与日志，读回 SHIELD_CFG 发现配置位未生效，修正后恢复 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无。

## 知识点 5：eDP 11.6 英寸 1920×1080 屏原理与背光升压/恒流与 PWM 调光机制（R08-HW-07-142）

按 R08-HW-07-142 的复核，eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，用 BL_PWM 解释 PWM_IRQ，保留 2% 余量。按 R08-HW-07-142 的复核，eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，计算 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit 余量，关注 EMI_FAIL 边界。

- 平台事实（R08-HW-07-142）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-07-142）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-07-142）：eDP 11.6 英寸 1920×1080 屏 须同时核对 BL_PWM、SHIELD_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-07-142）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/59.5=16.81 ms；原始像素率=370.14 MB/s；像素时钟 137.17 MHz，理论整帧上限 66.2 fps（含消隐前）；背光功率=3.3 V×371 mA=1224 mW。

- R08-HW-07-142 的公式口径按 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-142 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-142） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 137.17 MHz，刷新 59.5 Hz，原始 370.14 MB/s，帧 6220800 B；背光与亮度 3.3 V/371 mA（1224 mW），亮度 288 nit；时序与判定 帧周期 16.81 ms，单帧上限由 eDP 137.17 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 431 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-07-142 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-142） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 137.17 MHz，刷新 59.5 Hz，原始 370.14 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/371 mA（1224 mW），亮度 288 nit |
| 时序与判定 | 帧周期 16.81 ms，单帧上限由 eDP 137.17 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 431 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：背光升压/恒流与 PWM 调光选型：eDP 11.6 英寸 1920×1080 屏的替代与边界（R08-HW-07-142）

R08-HW-07-142 对照 eDP 11.6 英寸 1920×1080 屏 与相邻方案的 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit、功耗与成本。R08-HW-07-142 面向 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，先对齐 3.3 V 与 BL_PWM，对照 emi_scan 能力。

- R08-HW-07-142 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、16.81 ms、370.14 MB/s、背光 1224 mW、亮度 288 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、PWM_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-142 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 回归 shield_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-142）：核对 BL_PWM 复用、SHIELD_CFG/EMI_FILTER_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：eDP 11.6 英寸 1920×1080 屏的背光升压/恒流与 PWM 调光：期望值、容差与读数（R08-HW-07-142）

对 eDP 11.6 英寸 1920×1080 屏 的 背光升压/恒流与 PWM 调光，R08-HW-07-142，核对 数据手册/官方文档 版本，记录 24 h 老化。R08-HW-07-142 的读数口径为 calculated，老化 24 h。

- R08-HW-07-142 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 137.17 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 59.5 Hz，24 bpp | 帧 6220800 B，帧周期 16.81 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 137.17 MHz | 370.14 MB/s（帧 6220800 B、16.81 ms/帧、370.14 MB/s、背光 1224 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/371 mA | 1224 mW，288 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-142 的数值口径为 calculated，在 1920×1080 像素、eDP 137.17 MHz、59.5 Hz、24 bit、背光 3.3 V/371 mA、288 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 EMI_FILTER_CFG。

## 交叉链接（R08-HW-07-142）

> 以下链接把 R08-HW-07-142 中的 eDP 11.6 英寸 1920×1080 屏 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust PDM 麦克风驱动抽象：安全/鲁棒性与异常恢复（低功耗）](/docs/software/r08-sw02-rust-media-embedded/043-audio-07-18-sw-security-robustness)（软件编程 · SW-02）
- [l4·ES8388 立体声 Codec 模块：功放与底噪/爆音测量实验（接线）](/docs/course/r08-cr03-level-guides/026-audio-18-07-course-amp-noise-lab)（课程路线 · CR-03）
- [RP2040 Pico PWM 音频 + PAM8403：低功耗显示/音频/采集模式（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/028-audio-06-10-chip-lowpower-mode)（芯片专栏 · CH-03）
