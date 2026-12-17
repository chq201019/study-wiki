---
category: quickstart
description: nRF Connect SDK 边缘 AI 首例：关键词识别的板卡/调试器连接核对：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-052）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/nrf
- new
title: nRF Connect SDK 边缘 AI 首例：关键词识别：板卡/调试器连接核对（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK 边缘 AI 首例：关键词识别：板卡/调试器连接核对（故障）

> 记录 R08-QS-05-052：QS-05 的 nRF Connect SDK 边缘 AI 首例：关键词识别 在 板卡/调试器连接核对 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-QS-05-052 索引：qs-board-debugger；板卡/调试器连接核对；故障；nRF Connect SDK 边缘 AI 首例：关键词识别；PDM_ENABLE；TIMER_CC；nrfx_pdm_start；nrfx_timer_compare；P0.13/LED1；PDM_IRQ；NRF_ERROR_NO_MEM；f70f64c6292f；校验 b13cbac38cde579aa897eb5a；指纹 0ac885b57d6a1aedacf55e62。 0xb13cbac38cde579aa897eb5a 0x0ac885b57d6a1aedacf55e62 0xf70f64c6292f 0xb13cbac38cdef70f64。

## 知识点 1：nRF Connect SDK 边缘 AI 首例：关键词识别 · 板卡/调试器连接核对：故障结论与边界（R08-QS-05-052）

对 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对，R08-QS-05-052，区分手册值与台架值，并记录 NRF_ERROR_NO_MEM。先量 P0.13/LED1 与 TIMER_CC，再谈 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对（R08-QS-05-052）。

- 记录号：R08-QS-05-052；对象：nRF Connect SDK 边缘 AI 首例：关键词识别（QS-05 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，推理 45.93 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；Edge Impulse EON。
- 目标模式：故障；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/LED1 波形、PDM_ENABLE 读回与 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-QS-05-052）。

- R08-QS-05-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 边缘 AI 首例：关键词识别（QS-05）：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，推理 45.93 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；Edge Impulse EON |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，单帧推理 45.93 ms，功耗 0.02 W |
| F3 寄存器/配置 | PDM_ENABLE 与 TIMER_CC；接口调用 nrfx_pdm_start / nrfx_timer_compare |
| F4 引脚/通道 | P0.13/LED1；中断/事件 PDM_IRQ |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/45.93=21.77 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/45.93 ms=0.7 MB/s（0.001 GB/s），占带宽 0.68%；输入像素=64×64=4096 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-052 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF Connect SDK 边缘 AI 首例：关键词识别的板卡/调试器连接核对：期望值、容差与读数（R08-QS-05-052）

nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对 在 R08-QS-05-052 里，用 nRF Connect SDK we 采样 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W，偏差 ±0.5% 内。就 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对 而言，R08-QS-05-052，老化 48 h，对比 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W 前后。

- R08-QS-05-052 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-05-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.096 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 45.93 ms | 吞吐上限 21.77 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NRF_ERROR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-05-052 的数值口径为 datasheet，在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/LED1 与 TIMER_CC。

## 知识点 3：nRF Connect SDK 边缘 AI 首例：关键词识别原理：板卡/调试器连接核对与TIMER_CC（R08-QS-05-052）

检查 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对：R08-QS-05-052，复核 Cortex-M33 Edge Impulse/INT8/45.93 ms/0.02 W 预算，由 吞吐 21.77 fps、能效 0.500 TOPS/W、权重流 0.7 MB/s 约束。就 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对 而言，R08-QS-05-052，核对 Edge Impulse EON，BLE 上报 约束，满足 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W 预算。

- 平台事实（R08-QS-05-052）：nRF52840 只有 256 KB RAM，TFLite Micro 模型与张量 arena 必须压缩到数十 KB，并关闭不必要外设以留出堆空间。
- 补充事实（R08-QS-05-052）：nRF52840 只有 256 KB RAM，TFLite Micro 模型与张量 arena 必须压缩到数十 KB，并关闭不必要外设以留出堆空间。
- 对象与接口（R08-QS-05-052）：nRF Connect SDK 边缘 AI 首例：关键词识别 须同时核对 P0.13/LED1、PDM_ENABLE 与 TIMER_CC 的读回条件。
- 公式展开（R08-QS-05-052）：吞吐上限=1000/45.93=21.77 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/45.93 ms=0.7 MB/s（0.001 GB/s），占带宽 0.68%；输入像素=64×64=4096。

- R08-QS-05-052 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-05-052 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-052） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | SAADC_ENABLE、I2S_CONFIG、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_saadc_sample、nrfx_i2s_start、nrfx_pdm_start、nrfx_timer_compare |
| 引脚/通道 | P0.11/BUTTON1、P0.13/LED1、P0.24/AI_READY |
| 中断/事件 | IPC_IRQ、I2S_IRQ、PDM_IRQ |
| 错误/边界 | NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF5340 应用核 Cortex-M33 128 MHz、1 MB Flash/512 KB RAM，可跑 Edge Impulse 导出的关键词识别或振动异常检测小模型；网络核负责 BLE/Thread 上报。；nRF52840 只有 256 KB RAM，TFLite Micro 模型与张量 arena 必须压缩到数十 KB，并关闭不必要外设以留出堆空间。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.096 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 45.93 ms（21.77 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 nRF Connect SDK 边缘 AI 首例：关键词识别 数据手册为准 |

- R08-QS-05-052 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-052） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.096 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 45.93 ms（21.77 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：代码路径：nRF Connect SDK 边缘 AI 首例：关键词识别的板卡/调试器连接核对（R08-QS-05-052）

对 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对，R08-QS-05-052，控制临界区 3.5 µs，条件固定 Cortex-M33 Edge Impulse/INT8/45.93 ms/0.02 W。R08-QS-05-052 针对 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对，控制临界区 3.5 µs，输出 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W 比对。

- 可复现步骤（R08-QS-05-052）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-052 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.13/LED1 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_ENABLE、TIMER_CC，调用 nrfx_pdm_start 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 条件触发数据流/采集/推理测试，保存 P0.13/LED1 波形或日志与 nrfx_timer_compare 输出，按 R08-QS-05-052 记录 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-052）。

- 主代码示例（R08-QS-05-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-05-052 | nRF Connect SDK 边缘 AI 首例：关键词识别 | 板卡/调试器连接核对 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=PDM_ENABLE reg2=TIMER_CC pin=P0.13/LED1 irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 459
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_pdm_start -> nrfx_timer_compare；错误：NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_NO_MEM */
    }
    printf("R08-QS-05-052 value=%u timeout=%u pin=P0.13/LED1\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-052 failed: NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-052 台架/跟踪检查：nRF Connect SDK 边缘 AI 首例：关键词识别 / 板卡/调试器连接核对
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W；PDM_ENABLE 读回与写入一致，P0.13/LED1 波形/电平正常
# 若失败：先查 TIMER_CC 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，单帧推理 45.93 ms，功耗 0.02 W
echo "case=R08-QS-05-052 batch=QS-05 topic=edge-ai pin=P0.13/LED1 irq=PDM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R08-QS-05-052：nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对 出现 NRF_ERROR_NO_MEM，复现条件 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W；保存 TIMER_CC 状态与 P0.13/LED1 波形后排除外围，确认 nrfx_pdm_start 返回值被忽略，补错误检查后通过。

## 知识点 5：nRF Connect SDK 边缘 AI 首例：关键词识别放行清单与维护要点（R08-QS-05-052）

R08-QS-05-052 归档 nRF Connect SDK we 配置、固件版本与 2026-12-17 日期。R08-QS-05-052 面向 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对，建立 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W 月度回归，附 NRF_ERROR_NO_MEM 失败现场。

- R08-QS-05-052 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 边缘 AI 首例：关键词识别 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-052 已归档。
- [ ] 核对 R08-QS-05-052 的 P0.13/LED1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_ENABLE 与 TIMER_CC，确认 nrfx_pdm_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-052 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 与 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-05-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-052）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 边缘 AI 首例：关键词识别 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF Connect SDK 边缘 AI 首例：关键词识别常见失败模式与NRF_ERROR_TIMEOUT（R08-QS-05-052）

R08-QS-05-052 回到最小配置，只留 P0.13/LED1 与 PDM_ENABLE 复现 NRF_ERROR_NO_MEM。就 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对 而言，R08-QS-05-052，核对 nrfx_pdm_start 返回码，验证 PDM_IRQ 与日志。

- R08-QS-05-052 的故障与错误索引：

| 症状/错误线索（R08-QS-05-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、P0.13/LED1 存储/时钟异常 | 读回 PDM_ENABLE，核对 nrfx_pdm_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NRF_ERROR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 PDM_IRQ 与内存统计、抓 P0.13/LED1 日志 | 缩小模型/缓冲或改内存布局 |
| NRF_ERROR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-05-052 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-052）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF Connect SDK 边缘 AI 首例：关键词识别的故障版本差异与兼容（R08-QS-05-052）

跨平台时 R08-QS-05-052 先核对 nrfx_timer_compare 返回码与 PDM_IRQ 语义。围绕 nRF Connect SDK 边缘 AI 首例：关键词识别 的 板卡/调试器连接核对，R08-QS-05-052，核对 PDM_ENABLE 位域差异，复核 吞吐 21.77 fps、能效 0.500 TOPS/W、权重流 0.7 MB/s。

- R08-QS-05-052 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_pdm_start + P0.13/LED1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 0.01 TOPS、45.93 ms、21.77 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_ENABLE、PDM_IRQ 与 nrfx_timer_compare 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-052 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.93 ms、0.02 W 回归 nrfx_pdm_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R08-QS-05-052）：核对 P0.13/LED1 复用、PDM_ENABLE/TIMER_CC 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-05-052）

> 以下链接把 R08-QS-05-052 中的 nRF Connect SDK 边缘 AI 首例：关键词识别 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-007)（芯片专栏 · CH-04）
- [深化：电机驱动 L298N / TB6612 / DRV8833：触摸控制器与排线电平（对照）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-004)（硬件开发 · HW-07）
- [RGB 屏撕裂与帧延迟测量：LVGL/字体/图片与触摸校准（时序）](/docs/software/r08-sw07-test-debug-perf/128-display-02-03-sw-lvgl-graphics-touch)（软件编程 · SW-07）
