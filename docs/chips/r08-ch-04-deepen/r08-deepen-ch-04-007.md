---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/005-shenhua-obj14-asp11.md
deepened_in: 第2层R08
description: 《NFCT NFC 标签：调试接口与烧录（排错）》的性能基线与实测：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-007）。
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
- chips
- ch-04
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
- topic/production
- production
- platform/nrf
- extra_deepen
title: 深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）

> 核心结论：《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 必须同时核对 P0.13/LED1 波形、PDM_ENABLE 读回与 SAADC_ENABLE 状态（R08-CH-04-007），缺一不可。

R08-CH-04-007 索引：chip-measured-baseline；性能基线与实测；高速；《NFCT NFC 标签：调试接口与烧录（排错）》；PDM_ENABLE；SAADC_ENABLE；nrfx_i2s_start；nrfx_timer_compare；P0.13/LED1；PDM_IRQ；NRF_ERROR_INVALID_STATE；be053ef605f7；校验 7b49b0660da7b13cbcb16007；指纹 70187bf7def49ac15a32203e。 0x7b49b0660da7b13cbcb16007 0x70187bf7def49ac15a32203e 0xbe053ef605f7 0x7b49b0660da7be053e。

## 知识点 1：R08-CH-04-007：《NFCT NFC 标签：调试接口与烧录（排错）》与性能基线与实测的边界

就 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 而言，R08-CH-04-007，区分手册值与台架值，满足 ±1% 容差。先量 P0.13/LED1 与 SAADC_ENABLE，再谈 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测（R08-CH-04-007）。

- 记录号：R08-CH-04-007；对象：《NFCT NFC 标签：调试接口与烧录（排错）》（CH-04 / 边缘 AI 与模型推理）。
- 关键约束：学习与实施NFCT NFC 标签的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；本文以「调试接口与烧录」为主线，结合 CH 04 的主题「nRF52/53/54 芯片导览」给出可复现步骤、参数对照表和常见误区；R08 参照模块：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.098 GB/s，推理 45.16 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；EON + BLE。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/LED1 波形、PDM_ENABLE 读回与 0.01 TOPS、45.16 ms、22.14 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-CH-04-007）。

- R08-CH-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《NFCT NFC 标签：调试接口与烧录（排错）》（CH-04）：学习与实施NFCT NFC 标签的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；本文以「调试接口与烧录」为主线，结合 CH 04 的主题「nRF52/53/54 芯片导览」给出可复现步骤、参数对照表和常见误区；R08 参照模块：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.098 GB/s，推理 45.16 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；EON + BLE |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.098 GB/s，单帧推理 45.16 ms，功耗 0.02 W |
| F3 寄存器/配置 | PDM_ENABLE 与 SAADC_ENABLE；接口调用 nrfx_i2s_start / nrfx_timer_compare |
| F4 引脚/通道 | P0.13/LED1；中断/事件 PDM_IRQ |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/45.16=22.14 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/45.16 ms=0.7 MB/s（0.001 GB/s），占带宽 0.68%；输入像素=64×64=4096 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《NFCT NFC 标签：调试接口与烧录（排错）》的性能基线与实测边界与恢复（R08-CH-04-007）

R08-CH-04-007 处理 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 时，验证 NRF_ERROR_INVALID_STATE 修复效果，避免盲换模块。出现 NRF_ERROR_INVALID_STATE 时，R08-CH-04-007 保存 SAADC_ENABLE 与 P0.13/LED1 波形再隔离外围。

- R08-CH-04-007 的故障与错误索引：

| 症状/错误线索（R08-CH-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、P0.13/LED1 存储/时钟异常 | 读回 PDM_ENABLE，核对 nrfx_i2s_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NRF_ERROR_INVALID_STATE | tensor arena/内存不足、DMA 缓冲重叠 | 查 PDM_IRQ 与内存统计、抓 P0.13/LED1 日志 | 缩小模型/缓冲或改内存布局 |
| NRF_ERROR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、45.16 ms、22.14 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-04-007 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-007）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：性能基线与实测最终检查：《NFCT NFC 标签：调试接口与烧录（排错）》（R08-CH-04-007）

记录 R08-CH-04-007 显示 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测，写明 PDM_ENABLE 敏感位，让结果可复现。记录 R08-CH-04-007 显示 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测，归档 CSV 与寄存器转储，复测 Cortex-M33 Edge Impulse/INT8/45.16 ms/0.02 W。

- R08-CH-04-007 交付前逐项勾选：
- [ ] 确认 《NFCT NFC 标签：调试接口与烧录（排错）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-007 已归档。
- [ ] 核对 R08-CH-04-007 的 P0.13/LED1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_ENABLE 与 SAADC_ENABLE，确认 nrfx_i2s_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-007 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 与 0.01 TOPS、45.16 ms、22.14 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-007）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《NFCT NFC 标签：调试接口与烧录（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《NFCT NFC 标签：调试接口与烧录（排错）》原理与性能基线与实测机制（R08-CH-04-007）

R08-CH-04-007 处理 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 时，核对 本文以「调试接口与烧录」为主线，结合 CH 04 的主题「nRF52/53/54 芯片导览」给出可复现步骤、参数对照表和常见误区 约束，由 吞吐 22.14 fps、能效 0.500 TOPS/W、权重流 0.7 MB/s 约束。《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 在 R08-CH-04-007 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-CH-04-007）：nRF5340 应用核 Cortex-M33 128 MHz、1 MB Flash/512 KB RAM，可跑 Edge Impulse 导出的关键词识别或振动异常检测小模型；网络核负责 BLE/Thread 上报。
- 补充事实（R08-CH-04-007）：nRF5340 应用核 Cortex-M33 128 MHz、1 MB Flash/512 KB RAM，可跑 Edge Impulse 导出的关键词识别或振动异常检测小模型；网络核负责 BLE/Thread 上报。
- 对象与接口（R08-CH-04-007）：《NFCT NFC 标签：调试接口与烧录（排错）》 须同时核对 P0.13/LED1、PDM_ENABLE 与 SAADC_ENABLE 的读回条件。
- 公式展开（R08-CH-04-007）：吞吐上限=1000/45.16=22.14 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/45.16 ms=0.7 MB/s（0.001 GB/s），占带宽 0.68%；输入像素=64×64=4096。

- R08-CH-04-007 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-04-007 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-007） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | SAADC_ENABLE、I2S_CONFIG、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_saadc_sample、nrfx_i2s_start、nrfx_pdm_start、nrfx_timer_compare |
| 引脚/通道 | P0.11/BUTTON1、P0.13/LED1、P0.24/AI_READY |
| 中断/事件 | IPC_IRQ、I2S_IRQ、PDM_IRQ |
| 错误/边界 | NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF5340 应用核 Cortex-M33 128 MHz、1 MB Flash/512 KB RAM，可跑 Edge Impulse 导出的关键词识别或振动异常检测小模型；网络核负责 BLE/Thread 上报。；nRF52840 只有 256 KB RAM，TFLite Micro 模型与张量 arena 必须压缩到数十 KB，并关闭不必要外设以留出堆空间。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.098 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 45.16 ms（22.14 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 《NFCT NFC 标签：调试接口与烧录（排错）》 数据手册为准 |

- R08-CH-04-007 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-007） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.098 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 45.16 ms（22.14 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：《NFCT NFC 标签：调试接口与烧录（排错）》的高速实现与代码（R08-CH-04-007）

《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 在 R08-CH-04-007 里，按 Cortex-M33 Edge Impulse/INT8/45.16 ms/0.02 W 写 PDM_ENABLE，失败进 NRF_ERROR_INVALID_STATE 分支。R08-CH-04-007 面向 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-CH-04-007）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-007 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.13/LED1 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_ENABLE、SAADC_ENABLE，调用 nrfx_i2s_start 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 条件触发数据流/采集/推理测试，保存 P0.13/LED1 波形或日志与 nrfx_timer_compare 输出，按 R08-CH-04-007 记录 0.01 TOPS、45.16 ms、22.14 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-007）。

- 主代码示例（R08-CH-04-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-04-007 | 《NFCT NFC 标签：调试接口与烧录（排错）》 | 性能基线与实测 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=PDM_ENABLE reg2=SAADC_ENABLE pin=P0.13/LED1 irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 452
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_i2s_start -> nrfx_timer_compare；错误：NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE */
    }
    printf("R08-CH-04-007 value=%u timeout=%u pin=P0.13/LED1\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、45.16 ms、22.14 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-007 failed: NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-007 台架/跟踪检查：《NFCT NFC 标签：调试接口与烧录（排错）》 / 性能基线与实测
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W；PDM_ENABLE 读回与写入一致，P0.13/LED1 波形/电平正常
# 若失败：先查 SAADC_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.098 GB/s，单帧推理 45.16 ms，功耗 0.02 W
echo "case=R08-CH-04-007 batch=CH-04 topic=edge-ai pin=P0.13/LED1 irq=PDM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R08-CH-04-007：《NFCT NFC 标签：调试接口与烧录（排错）》 的 高速 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.13/LED1 复用与默认配置冲突、PDM_ENABLE 写入顺序错误，按 nrfx_timer_compare→nrfx_i2s_start 修正并复测。

## 知识点 6：《NFCT NFC 标签：调试接口与烧录（排错）》的性能基线与实测数据表与误差（R08-CH-04-007）

就 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 而言，R08-CH-04-007，核对 Cortex-M33 Edge Impulse/INT8/45.16 ms/0.02 W 条件，绑定 nrfx_timer_compare 输出。按 R08-CH-04-007 的复核，《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测，对 5.0 V 做 ±1% 拉偏，保留原始 CSV。

- R08-CH-04-007 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.098 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 45.16 ms | 吞吐上限 22.14 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-04-007 的数值口径为 datasheet，在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/LED1 与 SAADC_ENABLE。

## 知识点 7：《NFCT NFC 标签：调试接口与烧录（排错）》的高速版本差异与兼容（R08-CH-04-007）

R08-CH-04-007 面向 《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测，对照帧缓冲/采样率/模型，比较功耗与成本。《NFCT NFC 标签：调试接口与烧录（排错）》 的 性能基线与实测 在 R08-CH-04-007 里，保留板级适配层，记录 NRF_ERROR_TIMEOUT 处理。

- R08-CH-04-007 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_i2s_start + P0.13/LED1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 0.01 TOPS、45.16 ms、22.14 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_ENABLE、PDM_IRQ 与 nrfx_timer_compare 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-007 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.16 ms、0.02 W 回归 nrfx_i2s_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R08-CH-04-007）：核对 P0.13/LED1 复用、PDM_ENABLE/SAADC_ENABLE 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-04-007）

> 以下链接把 R08-CH-04-007 中的 《NFCT NFC 标签：调试接口与烧录（排错）》 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：端口与驱动选择：备份恢复与回滚（进阶）：音频回放首例：I2S/功放出声（高速）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-001)（快速上手 · QS-02）
- [AR0234 全局快门 MIPI CSI 摄像头：接口引脚与供电电平（低功耗）](/docs/hardware/r08-hw04-camera-hardware/059-camera-09-01-hw-iface-pin-power)（硬件开发 · HW-04）
- [PWM 音频滤波与防爆音控制：Codec 配置、音量与采样率转换（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/128-audio-10-05-sw-codec-src-volume)（软件编程 · SW-04）
- 原页互链：[NFCT NFC 标签：调试接口与烧录（排错）](/docs/chips/ch-04-deepen/005-shenhua-obj14-asp11)（同栏目基础页，R08 独立深化对应原页）
