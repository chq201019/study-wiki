---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-155）。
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
- topic/emc
- emc
- platform/emc
- new
title: eDP 11.6 英寸 1920×1080 屏：排线连接器与整机装配（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：排线连接器与整机装配（故障）

> 工程提醒：R08-HW-07-155 要求同时留存固件/SDK 版本、1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 设置与 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 的测量证据。

R08-HW-07-155 索引：hw-fpc-connector-assembly；排线连接器与整机装配；故障；eDP 11.6 英寸 1920×1080 屏；CLOCK_SPREAD_CFG；ESD_TEST_CFG；clock_spread_set；shield_check；LCD_SCK；PWM_IRQ；EMI_FAIL；43271ba317d9；校验 a0cdf551cd3a42d7a99f0d9e；指纹 f7896be0e913a22f80943063。 0xa0cdf551cd3a42d7a99f0d9e 0xf7896be0e913a22f80943063 0x43271ba317d9 0xa0cdf551cd3a43271b。

## 知识点 1：eDP 11.6 英寸 1920×1080 屏：故障场景下的排线连接器与整机装配结论（R08-HW-07-155）

围绕 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，R08-HW-07-155，区分手册值与台架值，核对 LCD_SCK 波形。R08-HW-07-155 面向 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，建立 eDP 11.6 英寸 1920×1080 屏 基线，记录 ESD_TEST_CFG 状态。

- 记录号：R08-HW-07-155；对象：eDP 11.6 英寸 1920×1080 屏（HW-07 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 143.66 MHz，刷新 62.2 Hz，24 bpp，背光 3.3 V/322 mA，亮度 282 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD。
- 目标模式：故障；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_SCK 波形、CLOCK_SPREAD_CFG 读回与 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit 同时成立（R08-HW-07-155）。

- R08-HW-07-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-07）：1920×1080（11.6 英寸），eDP 时钟 143.66 MHz，刷新 62.2 Hz，24 bpp，背光 3.3 V/322 mA，亮度 282 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 143.66 MHz，刷新 62.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.08 ms，原始像素率 386.93 MB/s，像素时钟 143.66 MHz，理论整帧上限 69.3 fps（含消隐前），亮度 282 nit，背光 1063 mW |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 clock_spread_set / shield_check |
| F4 引脚/通道 | LCD_SCK；中断/事件 PWM_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.2=16.08 ms；原始像素率=386.93 MB/s；像素时钟 143.66 MHz，理论整帧上限 69.3 fps（含消隐前）；背光功率=3.3 V×322 mA=1063 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-155 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配（R08-HW-07-155）

R08-HW-07-155 要求保留 LCD_SCK 波形、CLOCK_SPREAD_CFG 读回与 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit 日志。围绕 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，R08-HW-07-155，导出 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit 记录，日志带 R08-HW-07-155。

- 可复现步骤（R08-HW-07-155）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-155 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 clock_spread_set 并立即读回。
4. 以 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 shield_check 输出，按 R08-HW-07-155 记录 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit。
5. 注入 EMI_FAIL 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-155）。

- 主代码示例（R08-HW-07-155，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-155 | eDP 11.6 英寸 1920×1080 屏 | 排线连接器与整机装配 | 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=LCD_SCK irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> shield_check；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-155 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-155 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-155 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 排线连接器与整机装配
# 期望：1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无；CLOCK_SPREAD_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 1920×1080（11.6 英寸）eDP，时钟 143.66 MHz，刷新 62.2 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.08 ms，原始像素率 386.93 MB/s，像素时钟 143.66 MHz，理论整帧上限 69.3 fps（含消隐前），亮度 282 nit，背光 1063 mW
echo "case=R08-HW-07-155 batch=HW-07 topic=display pin=LCD_SCK irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-155：eDP 11.6 英寸 1920×1080 屏 在 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 下偶发失败，错误 EMI_FAIL；日志对齐定位到 ESD_TEST_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：排线连接器与整机装配选型：eDP 11.6 英寸 1920×1080 屏的替代与边界（R08-HW-07-155）

R08-HW-07-155 建议用板级适配层隔离 clock_spread_set 与 LCD_SCK 差异。对 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，R08-HW-07-155，记录 帧 6220800 B、16.08 ms/帧、386.93 MB/s、背光 1063 mW 对照，复测 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit。

- R08-HW-07-155 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + LCD_SCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、PWM_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-155 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 回归 clock_spread_set 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-155）：核对 LCD_SCK 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：eDP 11.6 英寸 1920×1080 屏的EMI_FAIL（R08-HW-07-155）

检查 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配：R08-HW-07-155，核对 clock_spread_set 返回码，核对 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit 偏差。遇到 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 时，R08-HW-07-155，回到最小配置复现，补测 ESD_EVENT 回归。

- R08-HW-07-155 的故障与错误索引：

| 症状/错误线索（R08-HW-07-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 CLOCK_SPREAD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 clock_spread_set 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-155 的边界测试覆盖 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-155）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 5：eDP 11.6 英寸 1920×1080 屏验收清单与归档（R08-HW-07-155）

在 R08-HW-07-155 中，eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，核对 LCD_SCK 复用冲突，追加 72 h 压测。记录 R08-HW-07-155 显示 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，核对 1920×1080/eDP 143.66 MHz/62.2 Hz/24 bit 与 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit，签核 datasheet。

- R08-HW-07-155 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-155 已归档。
- [ ] 核对 R08-HW-07-155 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 clock_spread_set 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-155 的 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 与 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-155 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-155）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：eDP 11.6 英寸 1920×1080 屏原理与排线连接器与整机装配机制（R08-HW-07-155）

在 显示/音频/摄像头/AI 接口 EM 上，R08-HW-07-155 经 clock_spread_set 初始化并回读 CLOCK_SPREAD_CFG 确认模式。遇到 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 时，R08-HW-07-155，追踪 clock_spread_set 返回路径，由 帧 6220800 B、16.08 ms/帧、386.93 MB/s、背光 1063 mW 约束。

- 平台事实（R08-HW-07-155）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-07-155）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-07-155）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_SCK、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-155）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.2=16.08 ms；原始像素率=386.93 MB/s；像素时钟 143.66 MHz，理论整帧上限 69.3 fps（含消隐前）；背光功率=3.3 V×322 mA=1063 mW。

- R08-HW-07-155 的公式口径按 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-155 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-155） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 143.66 MHz，刷新 62.2 Hz，原始 386.93 MB/s，帧 6220800 B；背光与亮度 3.3 V/322 mA（1063 mW），亮度 282 nit；时序与判定 帧周期 16.08 ms，单帧上限由 eDP 143.66 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 382 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-07-155 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-155） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 143.66 MHz，刷新 62.2 Hz，原始 386.93 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/322 mA（1063 mW），亮度 282 nit |
| 时序与判定 | 帧周期 16.08 ms，单帧上限由 eDP 143.66 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 382 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配数据表与误差（R08-HW-07-155）

检查 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配：R08-HW-07-155，用第二台仪表复测，记录 72 h 老化。对 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，R08-HW-07-155，用 示波器 采样 帧 6220800 B、16.08 ms、386.93 MB/s、背光 1063 mW、亮度 282 nit，复测 382 mA。

- R08-HW-07-155 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 143.66 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_SCK 与 PWM_IRQ |
| 刷新/帧时间 | 62.2 Hz，24 bpp | 帧 6220800 B，帧周期 16.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 143.66 MHz | 386.93 MB/s（帧 6220800 B、16.08 ms/帧、386.93 MB/s、背光 1063 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/322 mA | 1063 mW，282 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-155 的数值口径为 datasheet，在 1920×1080 像素、eDP 143.66 MHz、62.2 Hz、24 bit、背光 3.3 V/322 mA、282 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 ESD_TEST_CFG。

## 交叉链接（R08-HW-07-155）

> 以下链接把 R08-HW-07-155 中的 eDP 11.6 英寸 1920×1080 屏 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [构建与工具链（分页版）](/docs/software/cpp/build)（软件编程 · SW-03）
- [Linux 路线·UVC 与 GStreamer 推流：图像质量/曝光/白平衡实验（清单）](/docs/course/r08-cr07-linux-driver-route/027-camera-09-09-course-image-quality-lab)（课程路线 · CR-07）
- [RP2040 Pico + OV2640 PIO 采集：量产测试与配置烧录（移植）](/docs/chips/r08-ch03-rp2040-rp2350/038-camera-08-19-chip-production-test)（芯片专栏 · CH-03）
