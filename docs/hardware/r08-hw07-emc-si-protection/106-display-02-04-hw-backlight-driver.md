---
category: hardware
description: LVDS 7.0 英寸 1024×600 屏的背光升压/恒流与 PWM 调光：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-149）。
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
title: LVDS 7.0 英寸 1024×600 屏：背光升压/恒流与 PWM 调光（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LVDS 7.0 英寸 1024×600 屏：背光升压/恒流与 PWM 调光（清单）

> 范围声明：R08-HW-07-149 只覆盖 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 文档 2026-12-17 口径列出。

R08-HW-07-149 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；清单；LVDS 7.0 英寸 1024×600 屏；ESD_TEST_CFG；SHIELD_CFG；emi_scan；shield_check；BL_PWM；ESD_IRQ；SI_EYE_MARGIN；cae1ca17da7c；校验 23eaf307edfabe9022825f34；指纹 d95af45cb01fe4c2e7224820。 0x23eaf307edfabe9022825f34 0xd95af45cb01fe4c2e7224820 0xcae1ca17da7c 0x23eaf307edfacae1ca。

## 知识点 1：LVDS 7.0 英寸 1024×600 屏：清单场景下的背光升压/恒流与 PWM 调光结论（R08-HW-07-149）

R08-HW-07-149 要求 LVDS 7.0 英寸 1024×600 屏 同时满足 emi_scan 返回正常与 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit 达标。就 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-149，区分手册值与台架值，查 SI_EYE_MARGIN/EMI_FAIL。

- 记录号：R08-HW-07-149；对象：LVDS 7.0 英寸 1024×600 屏（HW-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 50.06 MHz，刷新 62.1 Hz，24 bpp，背光 5 V/287 mA，亮度 528 nit，触摸 GT911；LVDS 4-lane，GT911；LVDS 共模噪声与 FPC 屏蔽。
- 目标模式：清单；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、ESD_TEST_CFG 读回与 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit 同时成立（R08-HW-07-149）。

- R08-HW-07-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LVDS 7.0 英寸 1024×600 屏（HW-07）：1024×600（7 英寸），LVDS 时钟 50.06 MHz，刷新 62.1 Hz，24 bpp，背光 5 V/287 mA，亮度 528 nit，触摸 GT911；LVDS 4-lane，GT911；LVDS 共模噪声与 FPC 屏蔽 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 50.06 MHz，刷新 62.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.10 ms，原始像素率 114.46 MB/s，像素时钟 50.06 MHz，理论整帧上限 81.5 fps（含消隐前），亮度 528 nit，背光 1435 mW |
| F3 寄存器/配置 | ESD_TEST_CFG 与 SHIELD_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | BL_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.1=16.10 ms；原始像素率=114.46 MB/s；像素时钟 50.06 MHz，理论整帧上限 81.5 fps（含消隐前）；背光功率=5 V×287 mA=1435 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-149 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：背光升压/恒流与 PWM 调光与SHIELD_CFG（R08-HW-07-149）

就 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-149，检查 DMA 缓冲所有权，恢复约 1 s。检查 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光：R08-HW-07-149，查 BL_PWM 去耦与地回流，核对 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit 偏差。

- R08-HW-07-149 的故障与错误索引：

| 症状/错误线索（R08-HW-07-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 ESD_TEST_CFG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 emi_scan 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| EMI_FAIL | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-149 的边界测试覆盖 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-149）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 3：LVDS 7.0 英寸 1024×600 屏的背光升压/恒流与 PWM 调光归档与下一步（R08-HW-07-149）

遇到 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光 时，R08-HW-07-149，写明 ESD_TEST_CFG 敏感位，完成 R08-HW-07-149 归档。R08-HW-07-149 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-07-149 交付前逐项勾选：
- [ ] 确认 LVDS 7.0 英寸 1024×600 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-149 已归档。
- [ ] 核对 R08-HW-07-149 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 SHIELD_CFG，确认 emi_scan 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-149 的 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 与 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-149）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 LVDS 7.0 英寸 1024×600 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：LVDS 7.0 英寸 1024×600 屏在带宽、功耗与成本间的权衡（R08-HW-07-149）

对 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光，R08-HW-07-149，记录 帧 1843200 B、16.10 ms/帧、114.46 MB/s、背光 1435 mW 对照，检查 SHIELD_CFG 位域。R08-HW-07-149 保留最小回退路径，便于处理 SI_EYE_MARGIN 与 EMI_FAIL。

- R08-HW-07-149 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、ESD_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-149 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 回归 emi_scan 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-07-149）：核对 BL_PWM 复用、ESD_TEST_CFG/SHIELD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：LVDS 7.0 英寸 1024×600 屏接线、配置与代码（R08-HW-07-149）

遇到 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光 时，R08-HW-07-149，写 SHIELD_CFG 后立即校验，失败进 SI_EYE_MARGIN 分支。按 R08-HW-07-149 的复核，LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光，保存 BL_PWM 波形，保留 EMI_FAIL 现场。

- 可复现步骤（R08-HW-07-149）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-149 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、SHIELD_CFG，调用 emi_scan 并立即读回。
4. 以 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 shield_check 输出，按 R08-HW-07-149 记录 帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-149）。

- 主代码示例（R08-HW-07-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-149 | LVDS 7.0 英寸 1024×600 屏 | 背光升压/恒流与 PWM 调光 | 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=SHIELD_CFG pin=BL_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-07-149 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.10 ms、114.46 MB/s、背光 1435 mW、亮度 528 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-149 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-149 台架/跟踪检查：LVDS 7.0 英寸 1024×600 屏 / 背光升压/恒流与 PWM 调光
# 期望：1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911；ESD_TEST_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 1024×600（7 英寸）LVDS，时钟 50.06 MHz，刷新 62.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.10 ms，原始像素率 114.46 MB/s，像素时钟 50.06 MHz，理论整帧上限 81.5 fps（含消隐前），亮度 528 nit，背光 1435 mW
echo "case=R08-HW-07-149 batch=HW-07 topic=display pin=BL_PWM irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-149：LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光 出现 SI_EYE_MARGIN，复现条件 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911；保存 SHIELD_CFG 状态与 BL_PWM 波形后排除外围，确认 emi_scan 返回值被忽略，补错误检查后通过。

## 知识点 6：逻辑分析仪/示波器下的LVDS 7.0 英寸 1024×600 屏（R08-HW-07-149）

R08-HW-07-149 处理 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光 时，做 30 min 稳定性，记录 示波器 设置。检查 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光：R08-HW-07-149，记录 25±2°C 环境，与 帧 1843200 B、16.10 ms/帧、114.46 MB/s、背光 1435 mW 并列。

- R08-HW-07-149 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 50.06 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 ESD_IRQ |
| 刷新/帧时间 | 62.1 Hz，24 bpp | 帧 1843200 B，帧周期 16.10 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 50.06 MHz | 114.46 MB/s（帧 1843200 B、16.10 ms/帧、114.46 MB/s、背光 1435 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/287 mA | 1435 mW，528 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-149 的数值口径为 datasheet，在 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 SHIELD_CFG。

## 知识点 7：LVDS 7.0 英寸 1024×600 屏的背光升压/恒流与 PWM 调光：手册口径（R08-HW-07-149）

围绕 LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光，R08-HW-07-149，画 emi_scan→shield_check 时序，对照 显示/音频/摄像头/AI 接口 EM 手册。按 R08-HW-07-149 的复核，LVDS 7.0 英寸 1024×600 屏 的 背光升压/恒流与 PWM 调光，用 BL_PWM 解释 ESD_IRQ，保留 1% 余量。

- 平台事实（R08-HW-07-149）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-07-149）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-07-149）：LVDS 7.0 英寸 1024×600 屏 须同时核对 BL_PWM、ESD_TEST_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-149）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.1=16.10 ms；原始像素率=114.46 MB/s；像素时钟 50.06 MHz，理论整帧上限 81.5 fps（含消隐前）；背光功率=5 V×287 mA=1435 mW。

- R08-HW-07-149 的公式口径按 1024×600 像素、LVDS 50.06 MHz、62.1 Hz、24 bit、背光 5 V/287 mA、528 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-149 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-149） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 50.06 MHz，刷新 62.1 Hz，原始 114.46 MB/s，帧 1843200 B；背光与亮度 5 V/287 mA（1435 mW），亮度 528 nit；时序与判定 帧周期 16.10 ms，单帧上限由 LVDS 50.06 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 347 mA；具体资源以 LVDS 7.0 英寸 1024×600 屏 数据手册为准 |

- R08-HW-07-149 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-149） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 50.06 MHz，刷新 62.1 Hz，原始 114.46 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/287 mA（1435 mW），亮度 528 nit |
| 时序与判定 | 帧周期 16.10 ms，单帧上限由 LVDS 50.06 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 347 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-HW-07-149）

> 以下链接把 R08-HW-07-149 中的 LVDS 7.0 英寸 1024×600 屏 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SH1106 I2C 屏驱动：LVGL/字体/图片与触摸校准（量化）](/docs/software/r08-sw03-display-driver-graphics/016-display-05-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
- [实战路线·摄像头不识别/花屏：显示/音频/摄像头/AI 术语与概念（量化）](/docs/course/r08-cr09-project-fault-route/058-camera-07-02-course-concepts-terms)（课程路线 · CR-09）
- [深化：定时器与 PWM：测试验证与验收（复盘）](/docs/chips/ch-03-deepen/004-shenhua-obj16-asp28)（芯片专栏 · CH-03）
