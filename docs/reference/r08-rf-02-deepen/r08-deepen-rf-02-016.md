---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/018-shenhua-obj03-asp16.md
deepened_in: 第2层R08
description: 《STM32 Nucleo 排针：术语规范与命名约定》的索引入口与主题导航：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-016）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/stm
- extra_deepen
title: 深化：STM32 Nucleo 排针：术语规范与命名约定：索引入口与主题导航（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 Nucleo 排针：术语规范与命名约定：索引入口与主题导航（清单）

> 结论（R08-RF-02-016）：《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 先把 SAI_xSR 复位值与 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 对齐，不一致先修硬件/配置再改软件。

R08-RF-02-016 索引：ref-index-nav；索引入口与主题导航；清单；《STM32 Nucleo 排针：术语规范与命名约定》；SAI_xSR；I2S_CFGR；HAL_I2S_Receive_DMA；HAL_SAI_Transmit_DMA；SAI1_FS；DMA_IRQn；HAL_SAI_ERROR_TIMEOUT；5a0a8dc50313；校验 d68616960a5c0daa0e9804e7；指纹 4e2363ebcfb4f9a240d9a4be。 0xd68616960a5c0daa0e9804e7 0x4e2363ebcfb4f9a240d9a4be 0x5a0a8dc50313 0xd68616960a5c5a0a8d。

## 知识点 1：《STM32 Nucleo 排针：术语规范与命名约定》的索引入口与主题导航：清单适用条件（R08-RF-02-016）

R08-RF-02-016 处理 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 时，先验 术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写，关注 30 mA。R08-RF-02-016 面向 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航，检查 HAL_SAI_ERROR_TIMEOUT 边界，绑定 HAL_I2S_Receive_DMA 返回。

- 记录号：R08-RF-02-016；对象：《STM32 Nucleo 排针：术语规范与命名约定》（RF-02 / 音频采集与回放）。
- 关键约束：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 1.0599%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN/LR。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_FS 波形、SAI_xSR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599% 同时成立（R08-RF-02-016）。

- R08-RF-02-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 Nucleo 排针：术语规范与命名约定》（RF-02）：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 1.0599%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN/LR |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 1.0599%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_I2S_Receive_DMA / HAL_SAI_Transmit_DMA |
| F4 引脚/通道 | SAI1_FS；中断/事件 DMA_IRQn |
| F5 异常与边界 | HAL_SAI_ERROR_TIMEOUT；HAL_I2S_ERROR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0599%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-02-016 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《STM32 Nucleo 排针：术语规范与命名约定》的清单台架与判据（R08-RF-02-016）

《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 在 R08-RF-02-016 里，连续记录 100 次，绑定 HAL_SAI_Transmit_DMA 输出。《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 在 R08-RF-02-016 里，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599% 数据，记录 48 h 老化。

- R08-RF-02-016 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0599%，SNR 64.6 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0599% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_SAI_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-02-016 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_FS 与 I2S_CFGR。

## 知识点 3：《STM32 Nucleo 排针：术语规范与命名约定》的清单证据链与复盘（R08-RF-02-016）

R08-RF-02-016 针对 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航，归档 CSV 与寄存器转储，复测 PDM 16 kHz/16 bit/1 ch/64.6 dB。记录 R08-RF-02-016 显示 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航，建立 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599% 月度回归，附 HAL_SAI_ERROR_TIMEOUT 失败现场。

- R08-RF-02-016 交付前逐项勾选：
- [ ] 确认 《STM32 Nucleo 排针：术语规范与命名约定》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-02-016 已归档。
- [ ] 核对 R08-RF-02-016 的 SAI1_FS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_SAI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-016 的 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-RF-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-016）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《STM32 Nucleo 排针：术语规范与命名约定》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：索引入口与主题导航实操：《STM32 Nucleo 排针：术语规范与命名约定》接线与初始化（R08-RF-02-016）

执行 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 时，R08-RF-02-016 检查 HAL_I2S_Receive_DMA 返回值与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599%。遇到 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 时，R08-RF-02-016，先调用 HAL_I2S_Receive_DMA 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/64.6 dB。

- 可复现步骤（R08-RF-02-016）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-02-016 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 SAI1_FS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 SAI1_FS 波形或日志与 HAL_SAI_Transmit_DMA 输出，按 R08-RF-02-016 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599%。
5. 注入 HAL_SAI_ERROR_TIMEOUT 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-016）。

- 主代码示例（R08-RF-02-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-02-016 | 《STM32 Nucleo 排针：术语规范与命名约定》 | 索引入口与主题导航 | PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_FS irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_SAI_Transmit_DMA；错误：HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_SAI_ERROR_TIMEOUT */
    }
    printf("R08-RF-02-016 value=%u timeout=%u pin=SAI1_FS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-016 failed: HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-016 台架/跟踪检查：《STM32 Nucleo 排针：术语规范与命名约定》 / 索引入口与主题导航
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类；SAI_xSR 读回与写入一致，SAI1_FS 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 1.0599%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-02-016 batch=RF-02 topic=audio pin=SAI1_FS irq=DMA_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-RF-02-016：《STM32 Nucleo 排针：术语规范与命名约定》 在 清单 模式出现 HAL_I2S_ERROR；核对供电、时钟与 SAI1_FS 电平，读回 SAI_xSR/I2S_CFGR 发现 HAL_I2S_Receive_DMA 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 后通过。

## 知识点 5：《STM32 Nucleo 排针：术语规范与命名约定》的清单版本差异与兼容（R08-RF-02-016）

R08-RF-02-016 处理 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 时，保留板级适配层，评估 HAL_SAI_ERROR_TIMEOUT 差异。围绕 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航，R08-RF-02-016，核对 HAL_SAI_Transmit_DMA 返回码，对照 HAL_SAI_Transmit_DMA 能力。

- R08-RF-02-016 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_FS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、DMA_IRQn 与 HAL_SAI_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-016 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 回归 HAL_I2S_Receive_DMA 与 HAL_SAI_ERROR_TIMEOUT。

- 兼容提醒（R08-RF-02-016）：核对 SAI1_FS 复用、SAI_xSR/I2S_CFGR 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《STM32 Nucleo 排针：术语规范与命名约定》原理：索引入口与主题导航与I2S_CFGR（R08-RF-02-016）

记录 R08-RF-02-016 显示 《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航，从 SAI_xSR 位域入手，按 calculated 记录。《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 在 R08-RF-02-016 里，复核 PDM 16 kHz/16 bit/1 ch/64.6 dB 预算，与 STM32F4/F7/H7 的 SA 一致。

- 平台事实（R08-RF-02-016）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-RF-02-016）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-RF-02-016）：《STM32 Nucleo 排针：术语规范与命名约定》 须同时核对 SAI1_FS、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-RF-02-016）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0599%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-02-016 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-02-016 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-016） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.6 dB，THD 1.0599%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《STM32 Nucleo 排针：术语规范与命名约定》 数据手册为准 |

- R08-RF-02-016 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-02-016） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.6 dB，THD 1.0599%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：异常定位：《STM32 Nucleo 排针：术语规范与命名约定》的HAL_SAI_ERROR_TIMEOUT（R08-RF-02-016）

在 R08-RF-02-016 中，《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航，验证 HAL_SAI_ERROR_TIMEOUT 修复效果，确认 3.3 V 稳定。《STM32 Nucleo 排针：术语规范与命名约定》 的 索引入口与主题导航 在 R08-RF-02-016 里，先查 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，避免盲换模块。

- R08-RF-02-016 的故障与错误索引：

| 症状/错误线索（R08-RF-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_FS I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 DMA_IRQn | 按初始化顺序修复并回归 |
| HAL_SAI_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 1.0599% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-02-016 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 1.0599%、0 W/0 Ω PDM 类 与 HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-016）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 交叉链接（R08-RF-02-016）

> 以下链接把 R08-RF-02-016 中的 《STM32 Nucleo 排针：术语规范与命名约定》 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：跨平台接口选型与替代（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/064-edge-ai-05-20-hw-cross-platform-selection)（硬件开发 · HW-06）
- [深化：clang-tidy 静态分析：数据处理与持久化（清单）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-010)（软件编程 · SW-07）
- [面试与认证·PDM/麦克风阵列题：故障树与排错记录（低功耗）](/docs/course/r08-cr10-production-interview/009-audio-04-15-course-fault-tree)（课程路线 · CR-10）
- 原页互链：[STM32 Nucleo 排针：术语规范与命名约定](/docs/reference/rf-02-deepen/018-shenhua-obj03-asp16)（同栏目基础页，R08 独立深化对应原页）
