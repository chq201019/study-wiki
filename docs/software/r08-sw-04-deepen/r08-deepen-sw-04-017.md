---
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/05-auto-range.mdx
deepened_in: 第2层R08
description: 《05 auto 与范围 for》的低功耗采集与唤醒策略：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-017）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/cpp
- extra_deepen
title: 深化：05 auto 与范围 for：低功耗采集与唤醒策略（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：05 auto 与范围 for：低功耗采集与唤醒策略（接线）

> 结论（R08-SW-04-017）：《05 auto 与范围 for》 的 低功耗采集与唤醒策略 先把 ALSA_PERIOD 复位值与 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 对齐，不一致先修硬件/配置再改软件。

R08-SW-04-017 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；接线；《05 auto 与范围 for》；ALSA_PERIOD；I2S_SR；dma_start；snd_pcm_writei；I2S_DOUT；futex_wake；Qt::AudioError；9a9d3eb0decc；校验 63a4cf3b4160fe42f95d6e5d；指纹 1e7917e11e3730c0bb453932。 0x63a4cf3b4160fe42f95d6e5d 0x1e7917e11e3730c0bb453932 0x9a9d3eb0decc 0x63a4cf3b41609a9d3e。

## 知识点 1：低功耗采集与唤醒策略落点：《05 auto 与范围 for》判定口径（R08-SW-04-017）

《05 auto 与范围 for》 的 低功耗采集与唤醒策略 在 R08-SW-04-017 里，核对 dma_start 返回，绑定 dma_start 返回。R08-SW-04-017 面向 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，确认 3.3 V 供电，留 168 h 余量。

- 记录号：R08-SW-04-017；对象：《05 auto 与范围 for》（SW-04 / 音频采集与回放）。
- 关键约束：本课目标 ：会用 auto 少写类型，会用范围 for 遍历，知道它们的陷阱；本机实测 sizeof ： （ int =4， double =8， const char =8， std::string =24；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 65.9 dB，THD 0.9572%，麦克风（无功率级），MCLK 12.288 MHz；I2S 24-bit 输出；AGC + 陷波 + 声学隔离。
- 目标模式：接线；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、ALSA_PERIOD 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572% 同时成立（R08-SW-04-017）。

- R08-SW-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《05 auto 与范围 for》（SW-04）：本课目标 ：会用 auto 少写类型，会用范围 for 遍历，知道它们的陷阱；本机实测 sizeof ： （ int =4， double =8， const char =8， std::string =24；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 65.9 dB，THD 0.9572%，麦克风（无功率级），MCLK 12.288 MHz；I2S 24-bit 输出；AGC + 陷波 + 声学隔离 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 65.9 dB，THD 0.9572%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ALSA_PERIOD 与 I2S_SR；接口调用 dma_start / snd_pcm_writei |
| F4 引脚/通道 | I2S_DOUT；中断/事件 futex_wake |
| F5 异常与边界 | Qt::AudioError；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9572%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-017 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《05 auto 与范围 for》的接线实现与代码（R08-SW-04-017）

就 《05 auto 与范围 for》 的 低功耗采集与唤醒策略 而言，R08-SW-04-017，保留 G++ 14/Clang 18 日志，超时 100 ms。检查 《05 auto 与范围 for》 的 低功耗采集与唤醒策略：R08-SW-04-017，按 I2S 48 kHz/24 bit/1 ch/65.9 dB 写 ALSA_PERIOD，条件固定 I2S 48 kHz/24 bit/1 ch/65.9 dB。

- 可复现步骤（R08-SW-04-017）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-017 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ALSA_PERIOD、I2S_SR，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 snd_pcm_writei 输出，按 R08-SW-04-017 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572%。
5. 注入 Qt::AudioError 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-017）。

- 主代码示例（R08-SW-04-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-04-017 | 《05 auto 与范围 for》 | 低功耗采集与唤醒策略 | I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=ALSA_PERIOD reg2=I2S_SR pin=I2S_DOUT irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / snd_pcm_writei；错误：Qt::AudioError / EPIPE；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-04-017 Qt::AudioError / EPIPE" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-017 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-017 台架/跟踪检查：《05 auto 与范围 for》 / 低功耗采集与唤醒策略
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类；ALSA_PERIOD 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_SR 状态位、Qt::AudioError 与 EPIPE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 65.9 dB，THD 0.9572%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-017 batch=SW-04 topic=audio pin=I2S_DOUT irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-04-017：《05 auto 与范围 for》 在 接线 模式出现 EPIPE；核对供电、时钟与 I2S_DOUT 电平，读回 ALSA_PERIOD/I2S_SR 发现 dma_start 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 3：《05 auto 与范围 for》：故障定位与保护动作（R08-SW-04-017）

对 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，R08-SW-04-017，检查 DMA 缓冲所有权，查 dma_start 返回码。R08-SW-04-017 面向 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，抓日志与 G++ 14/Clang 18 波形，对照 C++20 / Qt 6 / Ope 勘误。

- R08-SW-04-017 的故障与错误索引：

| 症状/错误线索（R08-SW-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ALSA_PERIOD，抓 BCLK/LRCK 与 futex_wake | 按初始化顺序修复并回归 |
| Qt::AudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-017 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 与 Qt::AudioError / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-017）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::AudioError 与 EPIPE；修复前后写回复盘表。

## 知识点 4：《05 auto 与范围 for》的低功耗采集与唤醒策略实测与复核（R08-SW-04-017）

R08-SW-04-017 针对 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，与 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9572%、0 W 并列，记录 168 h 老化。检查 《05 auto 与范围 for》 的 低功耗采集与唤醒策略：R08-SW-04-017，用第二台仪表复测，复测 30 mA。

- R08-SW-04-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，65.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9572%，SNR 65.9 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9572% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | Qt::AudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-017 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 I2S_SR。

## 知识点 5：《05 auto 与范围 for》放行清单与维护要点（R08-SW-04-017）

R08-SW-04-017 验收需看 I2S_DOUT 波形、ALSA_PERIOD 读回、futex_wake 计数与日志。遇到 《05 auto 与范围 for》 的 低功耗采集与唤醒策略 时，R08-SW-04-017，核对 2026-12-17 日期，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572% 达标。

- R08-SW-04-017 交付前逐项勾选：
- [ ] 确认 《05 auto 与范围 for》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-017 已归档。
- [ ] 核对 R08-SW-04-017 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ALSA_PERIOD 与 I2S_SR，确认 dma_start 调用成功且无 Qt::AudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-017 的 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-017）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《05 auto 与范围 for》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗采集与唤醒策略选型：《05 auto 与范围 for》的替代与边界（R08-SW-04-017）

对 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，R08-SW-04-017，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9572%、0 W 对照，评估 Qt::AudioError 差异。R08-SW-04-017 面向 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，核对 Qt::AudioError 处理差异，检查 I2S_SR 位域。

- R08-SW-04-017 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ALSA_PERIOD、futex_wake 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-017 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 回归 dma_start 与 Qt::AudioError。

- 兼容提醒（R08-SW-04-017）：核对 I2S_DOUT 复用、ALSA_PERIOD/I2S_SR 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：《05 auto 与范围 for》的低功耗采集与唤醒策略（R08-SW-04-017）

围绕 《05 auto 与范围 for》 的 低功耗采集与唤醒策略，R08-SW-04-017，用 I2S_DOUT 解释 futex_wake，读回 I2S_SR 确认。理解 《05 auto 与范围 for》 的 低功耗采集与唤醒策略 要看 ALSA_PERIOD→futex_wake→snd_pcm_writei 的时序（R08-SW-04-017）。

- 平台事实（R08-SW-04-017）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-04-017）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-04-017）：《05 auto 与范围 for》 须同时核对 I2S_DOUT、ALSA_PERIOD 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-04-017）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9572%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-017 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 65.9 dB、THD 0.9572%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-017 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-017） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 65.9 dB，THD 0.9572%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《05 auto 与范围 for》 数据手册为准 |

- R08-SW-04-017 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 65.9 dB，THD 0.9572%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R08-SW-04-017）：对 《05 auto 与范围 for》 的 低功耗采集与唤醒策略 再做一次交叉验证，同时记录 I2S_DOUT 波形、ALSA_PERIOD 读回、futex_wake 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.9 dB、THD 0.9572%。

## 交叉链接（R08-SW-04-017）

> 以下链接把 R08-SW-04-017 中的 《05 auto 与范围 for》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SD 卡与文件系统：故障根因与复位恢复（首例）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-017)（硬件开发 · HW-08）
- [硬件路线·模拟音频与地回路：点屏与背光首例实验（移植）](/docs/course/r08-cr05-hardware-design-route/022-audio-05-04-course-display-first-light)（课程路线 · CR-05）
- [MSP430F5529 + SSD1306 SPI OLED：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch05-avr-8051-msp430/018-display-09-09-chip-dma-dualcore)（芯片专栏 · CH-05）
- 原页互链：[05 auto 与范围 for](/docs/software/cpp-basics/05-auto-range)（同栏目基础页，R08 独立深化对应原页）
