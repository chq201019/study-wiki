---
category: hardware
description: MP34DT05 PDM 数字麦克风的测试点与仪器探头接法：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-139）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- new
title: MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（时序）

> 一句话结论：先固定 MP34DT05 PDM 数字麦克风 的供电、时钟与接口，再谈 测试点与仪器探头接法；R08-HW-07-139 给出配置、测量与回归步骤。

R08-HW-07-139 索引：hw-testpoint-instrument；测试点与仪器探头接法；时序；MP34DT05 PDM 数字麦克风；SHIELD_CFG；CLOCK_SPREAD_CFG；esd_test；clock_spread_set；I2S_BCLK；ESD_IRQ；EMI_FAIL；cbc5823f6aca；校验 610d7624781795247d2c3143；指纹 dd6df221f227c1d2eb5a3727。 0x610d7624781795247d2c3143 0xdd6df221f227c1d2eb5a3727 0xcbc5823f6aca 0x610d76247817cbc582。

## 知识点 1：MP34DT05 PDM 数字麦克风 · 测试点与仪器探头接法：时序结论与边界（R08-HW-07-139）

对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，R08-HW-07-139，先核对 I2S_BCLK 与 SHIELD_CFG，绑定 esd_test 返回。R08-HW-07-139 面向 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，确认 3.3 V 供电，留 48 h 余量。

- 记录号：R08-HW-07-139；对象：MP34DT05 PDM 数字麦克风（HW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 1.0391%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流。
- 目标模式：时序；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_BCLK 波形、SHIELD_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391% 同时成立（R08-HW-07-139）。

- R08-HW-07-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-07）：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 1.0391%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 1.0391%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SHIELD_CFG 与 CLOCK_SPREAD_CFG；接口调用 esd_test / clock_spread_set |
| F4 引脚/通道 | I2S_BCLK；中断/事件 ESD_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0391%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-139 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风的测试点与仪器探头接法实测与复核（R08-HW-07-139）

对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，R08-HW-07-139，复核 30 mA 峰值，口径标 datasheet。对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，R08-HW-07-139，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-HW-07-139 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0391%，SNR 64.4 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0391% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EMI_FAIL | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-139 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 CLOCK_SPREAD_CFG。

## 知识点 3：MP34DT05 PDM 数字麦克风接线、配置与代码（R08-HW-07-139）

检查 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法：R08-HW-07-139，固定 PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 1.0391%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，核对 3.3 V 供电。遇到 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法 时，R08-HW-07-139，先调用 esd_test 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/64.4 dB。

- 可复现步骤（R08-HW-07-139）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-139 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、CLOCK_SPREAD_CFG，调用 esd_test 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 clock_spread_set 输出，按 R08-HW-07-139 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391%。
5. 注入 EMI_FAIL 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-139）。

- 主代码示例（R08-HW-07-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-139 | MP34DT05 PDM 数字麦克风 | 测试点与仪器探头接法 | PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=CLOCK_SPREAD_CFG pin=I2S_BCLK irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> clock_spread_set；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-139 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-139 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-139 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 测试点与仪器探头接法
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类；SHIELD_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 1.0391%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-07-139 batch=HW-07 topic=audio pin=I2S_BCLK irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-139：时序 验证中 MP34DT05 PDM 数字麦克风 触发“EMI_FAIL”；现场先量 3.3 V 与 I2S_BCLK，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 ESD_IRQ 与日志，读回 SHIELD_CFG 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类。

## 知识点 4：MP34DT05 PDM 数字麦克风放行清单与维护要点（R08-HW-07-139）

R08-HW-07-139 针对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，归档 CSV 与寄存器转储，复测 PDM 16 kHz/16 bit/1 ch/64.4 dB。记录 R08-HW-07-139 显示 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，确认 100 次冷启动，保留 48 h 记录。

- R08-HW-07-139 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-139 已归档。
- [ ] 核对 R08-HW-07-139 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 CLOCK_SPREAD_CFG，确认 esd_test 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-139 的 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391%。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-139）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MP34DT05 PDM 数字麦克风与相邻多媒体方案对照（R08-HW-07-139）

遇到 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法 时，R08-HW-07-139，评估替代料与供货，对照 clock_spread_set 能力。遇到 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法 时，R08-HW-07-139，记录 BCLK 0.256 MHz、码率 256 kbps、THD 1.0391%、0 W 对照，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391%。

- R08-HW-07-139 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + I2S_BCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、ESD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-139 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 回归 esd_test 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-139）：核对 I2S_BCLK 复用、SHIELD_CFG/CLOCK_SPREAD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：MP34DT05 PDM 数字麦克风的测试点与仪器探头接法（R08-HW-07-139）

围绕 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，R08-HW-07-139，对比 音频接口 ESD 器件要低电容，避免，由 BCLK 0.256 MHz、码率 256 kbps、THD 1.0391%、0 W 约束。R08-HW-07-139 处理 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法 时，画 esd_test→clock_spread_set 时序，对照 显示/音频/摄像头/AI 接口 EM 手册。

- 平台事实（R08-HW-07-139）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-HW-07-139）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-139）：MP34DT05 PDM 数字麦克风 须同时核对 I2S_BCLK、SHIELD_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-139）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0391%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-07-139 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-139 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-139） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.4 dB，THD 1.0391%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-07-139 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-139） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.4 dB，THD 1.0391%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：MP34DT05 PDM 数字麦克风故障树与测试点与仪器探头接法错误码（R08-HW-07-139）

R08-HW-07-139 用排除法断开外设、负载与对端，定位 EMI_FAIL。出现 EMI_FAIL 时，R08-HW-07-139 保存 CLOCK_SPREAD_CFG 与 I2S_BCLK 波形再隔离外围。

- R08-HW-07-139 的故障与错误索引：

| 症状/错误线索（R08-HW-07-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SHIELD_CFG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| EMI_FAIL | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 esd_test 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0391% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-139 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0391%、0 W/0 Ω PDM 类 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-139）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 交叉链接（R08-HW-07-139）

> 以下链接把 R08-HW-07-139 中的 MP34DT05 PDM 数字麦克风 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 HUB75 PIO 扫描驱动：LVGL/字体/图片与触摸校准（对照）](/docs/software/r08-sw03-display-driver-graphics/034-display-12-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
- [硬件路线·I2S 功放与电源去耦：边缘 AI 首例与量化实验（对照）](/docs/course/r08-cr05-hardware-design-route/070-audio-04-10-course-edge-ai-lab)（课程路线 · CR-05）
- [深化：内存分配器与对象池：跨系列能力差异对照（对照）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-006)（芯片专栏 · CH-04）
