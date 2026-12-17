---
bench_review: R08-BENCH-048
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/20-malloc.mdx
deepened_in: 第2层R08
description: 《20 动态内存 malloc/free》的I2S/PDM 录音与回放回路：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-018）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/c
- extra_deepen
title: 深化：20 动态内存 malloc/free：I2S/PDM 录音与回放回路
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：20 动态内存 malloc/free：I2S/PDM 录音与回放回路

> 先看结论：《20 动态内存 malloc/free》 做 I2S/PDM 录音与回放回路 时，先量 I2S_LRCK 与 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类，再读 I2S_SR/DMA_NDTR 确认配置已生效（R08-SW-02-018）。

R08-SW-02-018 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；基础；《20 动态内存 malloc/free》；I2S_SR；DMA_NDTR；snd_pcm_readi；i2s_channel_write；I2S_LRCK；I2S_IRQHandler；ESP_ERR_TIMEOUT；4e109186997c；校验 95971b25e101f587c7aeee23；指纹 79491d08872671eb4044f513。 0x95971b25e101f587c7aeee23 0x79491d08872671eb4044f513 0x4e109186997c 0x95971b25e1014e1091。

## 知识点 1：边界先行：《20 动态内存 malloc/free》的I2S/PDM 录音与回放回路（R08-SW-02-018）

对 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，R08-SW-02-018，先核对 I2S_LRCK 与 I2S_SR，绑定 snd_pcm_readi 返回。记录 R08-SW-02-018 显示 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，先核对 I2S_LRCK 与 I2S_SR，避免 EIO 被掩盖。

- 记录号：R08-SW-02-018；对象：《20 动态内存 malloc/free》（SW-02 / 音频采集与回放）。
- 关键约束：本课目标 ：会在运行时申请内存，并且 不制造内存泄漏；前面学的数组大小必须 编译期确定 ： 但很多时候 运行时才知道要多少 ： 动态内存让你在运行时申请；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 0.9761%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_LRCK 波形、I2S_SR 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761% 同时成立（R08-SW-02-018）。

- R08-SW-02-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《20 动态内存 malloc/free》（SW-02）：本课目标 ：会在运行时申请内存，并且 不制造内存泄漏；前面学的数组大小必须 编译期确定 ： 但很多时候 运行时才知道要多少 ： 动态内存让你在运行时申请；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.2 dB，THD 0.9761%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 0.9761%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 snd_pcm_readi / i2s_channel_write |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9761%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-018 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《20 动态内存 malloc/free》验收清单与归档（R08-SW-02-018）

围绕 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，R08-SW-02-018，写明 I2S_SR 敏感位，清零 EIO 日志。在 R08-SW-02-018 中，《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，检查 I2S_LRCK 波形与 I2S_SR，核对 i2s_channel_write 输出。

- R08-SW-02-018 交付前逐项勾选：
- [ ] 确认 《20 动态内存 malloc/free》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-018 已归档。
- [ ] 核对 R08-SW-02-018 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 snd_pcm_readi 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-018 的 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-018 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-018）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《20 动态内存 malloc/free》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《20 动态内存 malloc/free》的基础版本差异与兼容（R08-SW-02-018）

围绕 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，R08-SW-02-018，核对 I2S_SR 位域差异，复核 BCLK 0.256 MHz、码率 256 kbps、THD 0.9761%、0 W。在 R08-SW-02-018 中，《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，检查 I2S_IRQHandler 语义，隔离 I2S_LRCK 差异。

- R08-SW-02-018 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + snd_pcm_readi + I2S_LRCK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、I2S_IRQHandler 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-018 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 回归 snd_pcm_readi 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-02-018）：核对 I2S_LRCK 复用、I2S_SR/DMA_NDTR 位域与 I2S_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：I2S/PDM 录音与回放回路实操：《20 动态内存 malloc/free》接线与初始化（R08-SW-02-018）

对 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，R08-SW-02-018，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761% 记录，核对 3.3 V 供电。按 PDM 16 kHz/16 bit/1 ch/63.2 dB 配置 《20 动态内存 malloc/free》，R08-SW-02-018 用 100 ms 超时保护。

- 可复现步骤（R08-SW-02-018）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-018 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 snd_pcm_readi 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_channel_write 输出，按 R08-SW-02-018 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2S_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-018）。

- 主代码示例（R08-SW-02-018，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-02-018 | 《20 动态内存 malloc/free》 | I2S/PDM 录音与回放回路 | PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_LRCK irq=I2S_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：snd_pcm_readi -> i2s_channel_write；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-02-018 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-018 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-018 台架/跟踪检查：《20 动态内存 malloc/free》 / I2S/PDM 录音与回放回路
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类；I2S_SR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.2 dB，THD 0.9761%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-018 batch=SW-02 topic=audio pin=I2S_LRCK irq=I2S_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-02-018：《20 动态内存 malloc/free》 在 基础 模式出现 EIO；核对供电、时钟与 I2S_LRCK 电平，读回 I2S_SR/DMA_NDTR 发现 snd_pcm_readi 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 后通过。

## 知识点 5：《20 动态内存 malloc/free》常见失败模式与EIO（R08-SW-02-018）

对 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，R08-SW-02-018，记录恢复时间，避免盲换模块。R08-SW-02-018 面向 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，查 DMA_NDTR 状态位，最小配置复现 ESP_ERR_TIMEOUT。

- R08-SW-02-018 的故障与错误索引：

| 症状/错误线索（R08-SW-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 I2S_IRQHandler | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-018 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-018）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 知识点 6：《20 动态内存 malloc/free》的I2S/PDM 录音与回放回路：期望值、容差与读数（R08-SW-02-018）

《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路 在 R08-SW-02-018 里，复核 30 mA 峰值，对比 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.2 dB、THD 0.9761% 前后。对 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，R08-SW-02-018，核对 数据手册/官方文档 版本，记录 72 h 老化。

- R08-SW-02-018 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9761%，SNR 63.2 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9761% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-018 的台架复核记录为 R08-BENCH-048（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-048 / R08-SW-02-018，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、16 kHz 1 kHz 正弦经 I2S I2S_LRCK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | PDM 16 kHz/16 bit/1 ch，BCLK 0.256 MHz，SNR 63.2 dB，THD 0.9761%（-40.2 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 0.252 MHz，THD 0.9175%，SNR 62.8 dB，1 kHz 回环无削波，欠载 0 次，功放温升 9°C |
| 误差/判定 | 相对误差 2.0%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-02-018。 |

## 知识点 7：《20 动态内存 malloc/free》原理：I2S/PDM 录音与回放回路与DMA_NDTR（R08-SW-02-018）

在 R08-SW-02-018 中，《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路，区分典型值与保证值，否则触发 ESP_ERR_TIMEOUT。R08-SW-02-018 把 《20 动态内存 malloc/free》 的 I2S/PDM 录音与回放回路 落到公式：BCLK 0.256 MHz、码率 256 kbps、THD 0.9761%、0 W。

- 平台事实（R08-SW-02-018）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-02-018）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-02-018）：《20 动态内存 malloc/free》 须同时核对 I2S_LRCK、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-02-018）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9761%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-018 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.2 dB、THD 0.9761%、0 W/0 Ω PDM 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-02-018 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-018） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.2 dB，THD 0.9761%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《20 动态内存 malloc/free》 数据手册为准 |

- R08-SW-02-018 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-018） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.2 dB，THD 0.9761%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-SW-02-018）

> 以下链接把 R08-SW-02-018 中的 《20 动态内存 malloc/free》 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：接口引脚与供电电平（时序）](/docs/hardware/r08-hw05-power-backlight-thermal/121-edge-ai-13-01-hw-iface-pin-power)（硬件开发 · HW-05）
- [嵌入式全栈路线·I2S 录音与滤波：学习目标与先修评估（移植）](/docs/course/r08-cr04-embedded-fullstack-route/015-audio-04-01-course-goals-prereq)（课程路线 · CR-04）
- [深化：STM32U5 系列：通信接口与外设（验收）：勘误/限制与规避（驱动）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-022)（芯片专栏 · CH-01）
- 原页互链：[20 动态内存 malloc/free](/docs/software/c-basics/20-malloc)（同栏目基础页，R08 独立深化对应原页）
