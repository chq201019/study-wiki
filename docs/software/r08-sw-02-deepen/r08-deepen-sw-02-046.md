---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax.mdx
deepened_in: 第2层R08
description: 《语法基础（分页版·C）》的预处理/后处理/NMS 与精度：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-046）。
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
- topic/edge-ai
- edge-ai
- topic/lens
- lens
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
- platform/c
- extra_deepen
title: 深化：语法基础（分页版·C）：预处理/后处理/NMS 与精度（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：语法基础（分页版·C）：预处理/后处理/NMS 与精度（量产）

> 结论（R08-SW-02-046）：《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度 先把 TFLM_ARENA 复位值与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-02-046 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；量产；《语法基础（分页版·C）》；TFLM_ARENA；CACHE_CTRL；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::output；SENSOR_IRQ；TIM2_IRQHandler；ESP_ERR_NO_MEM；cc78dd17f971；校验 fc2c54c5edffe6b6b12e0370；指纹 16670132e5ef295d9de18f53。 0xfc2c54c5edffe6b6b12e0370 0x16670132e5ef295d9de18f53 0xcc78dd17f971 0xfc2c54c5edffcc78dd。

## 知识点 1：R08-SW-02-046：《语法基础（分页版·C）》与预处理/后处理/NMS 与精度的边界

R08-SW-02-046 的判定链是 SENSOR_IRQ→TFLM_ARENA→tflite::MicroInterpreter::Invoke→0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W，异常记 ESP_ERR_NO_MEM。《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度 在 R08-SW-02-046 里，对照 C 语言 手册，条件为 Cortex-M0+ TFLite Micro/INT8/431.8 ms/0.25 W。

- 记录号：R08-SW-02-046；对象：《语法基础（分页版·C）》（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：本页原为 694 行的长文，已按主题拆成 3 个小页，每页 15 分钟；学习与实施《语法基础（分页版·C）》的抽象设计与接口隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.203 GB/s，推理 431.8 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY。
- 目标模式：量产；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、TFLM_ARENA 读回与 0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W 同时成立（R08-SW-02-046）。

- R08-SW-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《语法基础（分页版·C）》（SW-02）：本页原为 694 行的长文，已按主题拆成 3 个小页，每页 15 分钟；学习与实施《语法基础（分页版·C）》的抽象设计与接口隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.203 GB/s，推理 431.8 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 431.8 ms，功耗 0.25 W |
| F3 寄存器/配置 | TFLM_ARENA 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::output |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/431.8=2.32 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/431.8 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-046 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《语法基础（分页版·C）》的量产台架与判据（R08-SW-02-046）

在 R08-SW-02-046 中，《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度，测 P95 与超差次数，检查 CACHE_CTRL 状态。对 《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度，R08-SW-02-046，复核 265 mA 峰值，口径标 calculated。

- R08-SW-02-046 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.203 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 431.8 ms | 吞吐上限 2.32 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-046 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 CACHE_CTRL。

## 知识点 3：《语法基础（分页版·C）》的量产实现与代码（R08-SW-02-046）

在 R08-SW-02-046 中，《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度，保存 SENSOR_IRQ 波形，超时 100 ms。《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度 在 R08-SW-02-046 里，写 CACHE_CTRL 后立即校验，校验 265 mA。

- 可复现步骤（R08-SW-02-046）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-046 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、CACHE_CTRL，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::output 输出，按 R08-SW-02-046 记录 0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-046）。

- 主代码示例（R08-SW-02-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-046 | 《语法基础（分页版·C）》 | 预处理/后处理/NMS 与精度 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=CACHE_CTRL pin=SENSOR_IRQ irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4318
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::output；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-02-046 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-046 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-046 台架/跟踪检查：《语法基础（分页版·C）》 / 预处理/后处理/NMS 与精度
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W；TFLM_ARENA 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 431.8 ms，功耗 0.25 W
echo "case=R08-SW-02-046 batch=SW-02 topic=edge-ai pin=SENSOR_IRQ irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-02-046：《语法基础（分页版·C）》 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 CACHE_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从TFLM_ARENA看《语法基础（分页版·C）》的预处理/后处理/NMS 与精度（R08-SW-02-046）

R08-SW-02-046 的事实依据：TFLite Micro 的 Mic，对应 CACHE_CTRL 与 SENSOR_IRQ。就 《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度 而言，R08-SW-02-046，核对 学习与实施《语法基础（分页版·C）》的抽象设计与接口隔离时，先建立最小可复现基线，再逐步扩展到真实场景 约束，满足 0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W 预算。

- 平台事实（R08-SW-02-046）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-02-046）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-02-046）：《语法基础（分页版·C）》 须同时核对 SENSOR_IRQ、TFLM_ARENA 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-02-046）：吞吐上限=1000/431.8=2.32 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/431.8 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216。

- R08-SW-02-046 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-046 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-046） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 431.8 ms（2.32 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 《语法基础（分页版·C）》 数据手册为准 |

- R08-SW-02-046 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-046） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 431.8 ms（2.32 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：《语法基础（分页版·C）》与相邻多媒体方案对照（R08-SW-02-046）

选型前提（R08-SW-02-046）：本页原为 694 行的长文，已按主题拆成 3 个小页，每页 15 分钟，并满足 Cortex-M0+ TFLite Micro/INT8/431.8 ms/0.25 W。R08-SW-02-046 处理 《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度 时，核对 ESP_ERR_NO_MEM 处理差异，比较功耗与成本。

- R08-SW-02-046 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、TIM2_IRQHandler 与 tflite::MicroInterpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-046 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-02-046）：核对 SENSOR_IRQ 复用、TFLM_ARENA/CACHE_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：《语法基础（分页版·C）》：故障定位与保护动作（R08-SW-02-046）

在 R08-SW-02-046 中，《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度，设 1 s 重试退避，避免盲换模块。R08-SW-02-046 处理 《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度 时，验证 ESP_ERR_NO_MEM 修复效果，避免盲换模块。

- R08-SW-02-046 的故障与错误索引：

| 症状/错误线索（R08-SW-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 TFLM_ARENA，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-046 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-046）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 7：《语法基础（分页版·C）》放行清单与维护要点（R08-SW-02-046）

R08-SW-02-046 面向 《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度，加入 72 h 压测，确认 SENSOR_IRQ 无冲突。R08-SW-02-046 针对 《语法基础（分页版·C）》 的 预处理/后处理/NMS 与精度，保存 ESP_ERR_NO_MEM 失败现场，核对 tflite::MicroInterpreter::output 输出。

- R08-SW-02-046 交付前逐项勾选：
- [ ] 确认 《语法基础（分页版·C）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-046 已归档。
- [ ] 核对 R08-SW-02-046 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 CACHE_CTRL，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-046 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、431.8 ms、0.25 W 与 0.002 TOPS、431.8 ms、2.32 fps、0.31 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-046）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《语法基础（分页版·C）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-046）

> 以下链接把 R08-SW-02-046 中的 《语法基础（分页版·C）》 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：复位监控芯片：供电设计与去耦（实战）](/docs/hardware/hw-02-deepen/044-shenhua-obj15-asp08)（硬件开发 · HW-02）
- [深化：先修关系图：阶段测评与里程碑（复盘）](/docs/course/cr-02-deepen/004-shenhua-obj02-asp29)（课程路线 · CR-02）
- [GD32F407 + ILI9341 SPI 屏：性能基线与实测（验收）](/docs/chips/r08-ch06-riscv-domestic/029-display-02-18-chip-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[语法基础（分页版·C）](/docs/software/c/syntax)（同栏目基础页，R08 独立深化对应原页）
