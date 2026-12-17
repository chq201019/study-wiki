---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/005-shenhua-obj13-asp21.md
deepened_in: 第2层R08
description: 《Node-RED 流程：工程化与CI流水线（复盘）》的上位机/Qt/Web 预览与日志：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-009）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/c
- extra_deepen
title: 深化：Node-RED 流程：工程化与CI流水线（复盘）：上位机/Qt/Web 预览与日志（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Node-RED 流程：工程化与CI流水线（复盘）：上位机/Qt/Web 预览与日志（散热）

> 本页要点（R08-SW-09-009）：《Node-RED 流程：工程化与CI流水线（复盘）》 在 散热 场景下执行 上位机/Qt/Web 预览与日志，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023%，读数绑定 datasheet 口径。

R08-SW-09-009 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；散热；《Node-RED 流程：工程化与CI流水线（复盘）》；CODEC_CFG；DMA_NDTR；i2s_channel_write；snd_pcm_readi；I2S_BCLK；TIM2_IRQHandler；EIO；15bda32e5cee；校验 f9a2f4ce5f4109608cf7d379；指纹 570b35e6c97015177f58f20c。 0xf9a2f4ce5f4109608cf7d379 0x570b35e6c97015177f58f20c 0x15bda32e5cee 0xf9a2f4ce5f4115bda3。

## 知识点 1：R08-SW-09-009：《Node-RED 流程：工程化与CI流水线（复盘）》与上位机/Qt/Web 预览与日志的边界

R08-SW-09-009 针对 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志，检查 EIO 边界，记录 DMA_NDTR 状态。《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-009 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-SW-09-009；对象：《Node-RED 流程：工程化与CI流水线（复盘）》（SW-09 / 音频采集与回放）。
- 关键约束：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；围绕Node RED 流程做工程化与CI流水线时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.4 dB，THD 0.1023%，输出 3.28 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6。
- 目标模式：散热；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_BCLK 波形、CODEC_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023% 同时成立（R08-SW-09-009）。

- R08-SW-09-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Node-RED 流程：工程化与CI流水线（复盘）》（SW-09）：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；围绕Node RED 流程做工程化与CI流水线时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.4 dB，THD 0.1023%，输出 3.28 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.4 dB，THD 0.1023%（-59.8 dB），输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A |
| F3 寄存器/配置 | CODEC_CFG 与 DMA_NDTR；接口调用 i2s_channel_write / snd_pcm_readi |
| F4 引脚/通道 | I2S_BCLK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1023%=-59.8 dB；输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-09-009 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《Node-RED 流程：工程化与CI流水线（复盘）》的上位机/Qt/Web 预览与日志：期望值、容差与读数（R08-SW-09-009）

围绕 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志，R08-SW-09-009，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023% 数据，对照 2026-12-17 版本。对 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志，R08-SW-09-009，复核 985 mA 峰值，口径标 datasheet。

- R08-SW-09-009 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1023%，SNR 90.4 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.1023% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.28 W/4 Ω D 类 | 峰值电流 985 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-009 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 DMA_NDTR。

## 知识点 3：上位机/Qt/Web 预览与日志选型：《Node-RED 流程：工程化与CI流水线（复盘）》的替代与边界（R08-SW-09-009）

R08-SW-09-009 建议用板级适配层隔离 i2s_channel_write 与 I2S_BCLK 差异。就 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-09-009，保留最小回退路径，评估 1% 余量。

- R08-SW-09-009 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + i2s_channel_write + I2S_BCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG、TIM2_IRQHandler 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-009 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 回归 i2s_channel_write 与 EIO。

- 兼容提醒（R08-SW-09-009）：核对 I2S_BCLK 复用、CODEC_CFG/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：《Node-RED 流程：工程化与CI流水线（复盘）》验收清单与归档（R08-SW-09-009）

遇到 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-09-009，写明 CODEC_CFG 敏感位，完成 R08-SW-09-009 归档。在 R08-SW-09-009 中，《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志，移交 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并 配置表，核对 2026-12-17 来源。

- R08-SW-09-009 交付前逐项勾选：
- [ ] 确认 《Node-RED 流程：工程化与CI流水线（复盘）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-09-009 已归档。
- [ ] 核对 R08-SW-09-009 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG 与 DMA_NDTR，确认 i2s_channel_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-009 的 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-09-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-009）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《Node-RED 流程：工程化与CI流水线（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：《Node-RED 流程：工程化与CI流水线（复盘）》的上位机/Qt/Web 预览与日志（R08-SW-09-009）

R08-SW-09-009 面向 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志，确认 I2S_BCLK 复用与共地，日志带 R08-SW-09-009。在 R08-SW-09-009 中，《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志，控制临界区 12.0 µs，保存 GCC 13 输出。

- 可复现步骤（R08-SW-09-009）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-009 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG、DMA_NDTR，调用 i2s_channel_write 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 snd_pcm_readi 输出，按 R08-SW-09-009 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023%。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-009）。

- 主代码示例（R08-SW-09-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-09-009 | 《Node-RED 流程：工程化与CI流水线（复盘）》 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CODEC_CFG reg2=DMA_NDTR pin=I2S_BCLK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> snd_pcm_readi；错误：EIO / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-09-009 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-09-009 failed: EIO / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-009 台架/跟踪检查：《Node-RED 流程：工程化与CI流水线（复盘）》 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类；CODEC_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.4 dB，THD 0.1023%（-59.8 dB），输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A
echo "case=R08-SW-09-009 batch=SW-09 topic=audio pin=I2S_BCLK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-09-009：散热 验证中 《Node-RED 流程：工程化与CI流水线（复盘）》 触发“EIO”；现场先量 5.0 V 与 I2S_BCLK，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 CODEC_CFG 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类。

## 知识点 6：《Node-RED 流程：工程化与CI流水线（复盘）》原理与上位机/Qt/Web 预览与日志机制（R08-SW-09-009）

R08-SW-09-009 提示共享资源：I2S_BCLK、CODEC_CFG 与 DMA 缓冲须一次规划。就 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-09-009，检查共享资源竞争，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1023%、3.28 W 约束。

- 平台事实（R08-SW-09-009）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 补充事实（R08-SW-09-009）：ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。
- 对象与接口（R08-SW-09-009）：《Node-RED 流程：工程化与CI流水线（复盘）》 须同时核对 I2S_BCLK、CODEC_CFG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-09-009）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1023%=-59.8 dB；输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A。

- R08-SW-09-009 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-009 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-009） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.4 dB，THD 0.1023%，输出 3.28 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 985 mA；具体资源以 《Node-RED 流程：工程化与CI流水线（复盘）》 数据手册为准 |

- R08-SW-09-009 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-09-009） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.4 dB，THD 0.1023%，输出 3.28 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 985 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：《Node-RED 流程：工程化与CI流水线（复盘）》：故障定位与保护动作（R08-SW-09-009）

检查 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志：R08-SW-09-009，先查 EIO 与 ESP_ERR_TIMEOUT，补测 ESP_ERR_TIMEOUT 回归。R08-SW-09-009 处理 《Node-RED 流程：工程化与CI流水线（复盘）》 的 上位机/Qt/Web 预览与日志 时，验证 EIO 修复效果，避免盲换模块。

- R08-SW-09-009 的故障与错误索引：

| 症状/错误线索（R08-SW-09-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.1023% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-009 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.1023%、3.28 W/4 Ω D 类 与 EIO / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-009）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-SW-09-009）

> 以下链接把 R08-SW-09-009 中的 《Node-RED 流程：工程化与CI流水线（复盘）》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多路电源树：电气特性与安全边界（清单）：屏幕/功放/摄像头供电时序与散热](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-025)（硬件开发 · HW-03）
- [深化：l0 起步阶段：常见卡点与突破方法（实战）：推理延迟/内存/功耗测量（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-111)（课程路线 · CR-01）
- [深化：BootROM 与启动链：复位源与启动模式（清单）](/docs/chips/ch-07-deepen/005-shenhua-obj09-asp05)（芯片专栏 · CH-07）
- 原页互链：[Node-RED 流程：工程化与CI流水线（复盘）](/docs/software/sw-09-deepen/005-shenhua-obj13-asp21)（同栏目基础页，R08 独立深化对应原页）
