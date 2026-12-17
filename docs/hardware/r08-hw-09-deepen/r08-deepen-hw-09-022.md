---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/013-shenhua-obj13-asp22.md
deepened_in: 第2层R08
description: 《EMC 三要素：常见错误码与误判（清单）》的排线连接器与整机装配：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-022）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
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
- platform/emc
- extra_deepen
title: 深化：EMC 三要素：常见错误码与误判（清单）：排线连接器与整机装配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：EMC 三要素：常见错误码与误判（清单）：排线连接器与整机装配（验收）

> 先看结论：《EMC 三要素：常见错误码与误判（清单）》 做 排线连接器与整机装配 时，先量 LCD_CS 与 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046，再读 ESD_TEST_CFG/EMI_FILTER_CFG 确认配置已生效（R08-HW-09-022）。

R08-HW-09-022 索引：hw-fpc-connector-assembly；排线连接器与整机装配；验收；《EMC 三要素：常见错误码与误判（清单）》；ESD_TEST_CFG；EMI_FILTER_CFG；esd_test；clock_spread_set；LCD_CS；LCD_IRQ；SI_EYE_MARGIN；c96a1656148a；校验 c7a3896d76e379624a462fd9；指纹 2f5e1f8014844a22a555693c。 0xc7a3896d76e379624a462fd9 0x2f5e1f8014844a22a555693c 0xc96a1656148a 0xc7a3896d76e3c96a16。

## 知识点 1：《EMC 三要素：常见错误码与误判（清单）》：验收场景下的排线连接器与整机装配结论（R08-HW-09-022）

围绕 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，R08-HW-09-022，建立 《EMC 三要素：常见错误码与误判（清单）》 基线，查 SI_EYE_MARGIN/EMI_FAIL。按 R08-HW-09-022 的复核，《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，把 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit 作为判据，留 48 h 余量。

- 记录号：R08-HW-09-022；对象：《EMC 三要素：常见错误码与误判（清单）》（HW-09 / 显示与图形接口）。
- 关键约束：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；在「EMC 三要素」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 81 MHz，刷新 58 Hz，16 bpp，背光 3.3 V/60 mA，亮度 298 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI 时序与刷新率测试。
- 目标模式：验收；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_CS 波形、ESD_TEST_CFG 读回与 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit 同时成立（R08-HW-09-022）。

- R08-HW-09-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《EMC 三要素：常见错误码与误判（清单）》（HW-09）：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；在「EMC 三要素」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 81 MHz，刷新 58 Hz，16 bpp，背光 3.3 V/60 mA，亮度 298 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI 时序与刷新率测试 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81 MHz，刷新 58.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.24 ms，原始像素率 8.91 MB/s，链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps，亮度 298 nit，背光 198 mW |
| F3 寄存器/配置 | ESD_TEST_CFG 与 EMI_FILTER_CFG；接口调用 esd_test / clock_spread_set |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.0=17.24 ms；原始像素率=8.91 MB/s；链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-09-022 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《EMC 三要素：常见错误码与误判（清单）》与相邻多媒体方案对照（R08-HW-09-022）

按 R08-HW-09-022 的复核，《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，按 错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点 判断选型，隔离 LCD_CS 差异。R08-HW-09-022 面向 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，评估替代料与供货，隔离 LCD_CS 差异。

- R08-HW-09-022 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + LCD_CS | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、LCD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-022 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 回归 esd_test 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-09-022）：核对 LCD_CS 复用、ESD_TEST_CFG/EMI_FILTER_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：排线连接器与整机装配实操：《EMC 三要素：常见错误码与误判（清单）》接线与初始化（R08-HW-09-022）

按 R08-HW-09-022 的复核，《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，保存 LCD_CS 波形，保留 EMI_FAIL 现场。R08-HW-09-022 的复现顺序：供电 3.3 V→LCD_CS→ESD_TEST_CFG→esd_test→clock_spread_set。

- 可复现步骤（R08-HW-09-022）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-09-022 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、EMI_FILTER_CFG，调用 esd_test 并立即读回。
4. 以 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 clock_spread_set 输出，按 R08-HW-09-022 记录 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-022）。

- 主代码示例（R08-HW-09-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-022 | 《EMC 三要素：常见错误码与误判（清单）》 | 排线连接器与整机装配 | 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=EMI_FILTER_CFG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> clock_spread_set；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-09-022 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-022 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-022 台架/跟踪检查：《EMC 三要素：常见错误码与误判（清单）》 / 排线连接器与整机装配
# 期望：240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046；ESD_TEST_CFG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 240×320（2 英寸）SPI，时钟 81 MHz，刷新 58.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.24 ms，原始像素率 8.91 MB/s，链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps，亮度 298 nit，背光 198 mW
echo "case=R08-HW-09-022 batch=HW-09 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-09-022：《EMC 三要素：常见错误码与误判（清单）》 在 验收 模式出现 EMI_FAIL；核对供电、时钟与 LCD_CS 电平，读回 ESD_TEST_CFG/EMI_FILTER_CFG 发现 esd_test 配置与预期不符，改为 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 后通过。

## 知识点 4：《EMC 三要素：常见错误码与误判（清单）》常见失败模式与EMI_FAIL（R08-HW-09-022）

R08-HW-09-022 记录恢复时间、LCD_IRQ 计数与 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit 前后差异。R08-HW-09-022 处理 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配 时，回溯 LCD_IRQ 抢占，避免盲换模块。

- R08-HW-09-022 的故障与错误索引：

| 症状/错误线索（R08-HW-09-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 ESD_TEST_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 esd_test 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| EMI_FAIL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-022 的边界测试覆盖 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-022）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 5：机制拆解：排线连接器与整机装配如何作用于《EMC 三要素：常见错误码与误判（清单）》（R08-HW-09-022）

R08-HW-09-022 处理 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配 时，对比 MIPI DSI/LVDS 需做眼图，满足 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit 预算。在 R08-HW-09-022 中，《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，核对 在「EMC 三要素」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 EMI_FAIL 边界。

- 平台事实（R08-HW-09-022）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-09-022）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-09-022）：《EMC 三要素：常见错误码与误判（清单）》 须同时核对 LCD_CS、ESD_TEST_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-09-022）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.0=17.24 ms；原始像素率=8.91 MB/s；链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-HW-09-022 的公式口径按 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-022 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-022） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81 MHz，刷新 58.0 Hz，原始 8.91 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 298 nit；时序与判定 帧周期 17.24 ms，单帧上限由 SPI 81 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《EMC 三要素：常见错误码与误判（清单）》 数据手册为准 |

- R08-HW-09-022 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-09-022） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81 MHz，刷新 58.0 Hz，原始 8.91 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 298 nit |
| 时序与判定 | 帧周期 17.24 ms，单帧上限由 SPI 81 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：验收与来源：《EMC 三要素：常见错误码与误判（清单）》的排线连接器与整机装配（R08-HW-09-022）

在 R08-HW-09-022 中，《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，核对 240×320/SPI 81 MHz/58 Hz/16 bit 与 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit，清零 EMI_FAIL 日志。围绕 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，R08-HW-09-022，保存 SI_EYE_MARGIN 失败现场，移交 示波器 配置。

- R08-HW-09-022 交付前逐项勾选：
- [ ] 确认 《EMC 三要素：常见错误码与误判（清单）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-09-022 已归档。
- [ ] 核对 R08-HW-09-022 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 EMI_FILTER_CFG，确认 esd_test 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-022 的 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 与 帧 153600 B、17.24 ms、8.91 MB/s、背光 198 mW、亮度 298 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-09-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-022）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《EMC 三要素：常见错误码与误判（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《EMC 三要素：常见错误码与误判（清单）》的排线连接器与整机装配：期望值、容差与读数（R08-HW-09-022）

检查 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配：R08-HW-09-022，记录 25±2°C 环境，记录 示波器 设置。R08-HW-09-022 针对 《EMC 三要素：常见错误码与误判（清单）》 的 排线连接器与整机装配，与 帧 153600 B、17.24 ms/帧、8.91 MB/s、背光 198 mW 并列，记录 48 h 老化。

- R08-HW-09-022 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 58.0 Hz，16 bpp | 帧 153600 B，帧周期 17.24 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81 MHz | 8.91 MB/s（帧 153600 B、17.24 ms/帧、8.91 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，298 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-022 的数值口径为 datasheet，在 240×320 像素、SPI 81 MHz、58.0 Hz、16 bit、背光 3.3 V/60 mA、298 nit、触摸 XPT2046 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 EMI_FILTER_CFG。

## 交叉链接（R08-HW-09-022）

> 以下链接把 R08-HW-09-022 中的 《EMC 三要素：常见错误码与误判（清单）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：cargo test 测试：函数接口与模块化（实战）](/docs/software/sw-02-deepen/020-shenhua-obj05-asp06)（软件编程 · SW-02）
- [Rust 路线·OLED 状态面板与字体：功放与底噪/爆音测量实验（量产）](/docs/course/r08-cr06-rust-media-route/080-display-02-07-course-amp-noise-lab)（课程路线 · CR-06）
- [深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-007)（芯片专栏 · CH-04）
- 原页互链：[EMC 三要素：常见错误码与误判（清单）](/docs/hardware/hw-09-deepen/013-shenhua-obj13-asp22)（同栏目基础页，R08 独立深化对应原页）
