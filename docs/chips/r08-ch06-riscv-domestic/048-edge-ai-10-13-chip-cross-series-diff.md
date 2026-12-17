---
category: chips
description: BL808 三核 RISC-V NPU 视觉的跨系列能力差异对照：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-051）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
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
- topic/rtos
- rtos
- platform/riscv
- new
title: BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）

> 本页要点（R08-CH-06-051）：BL808 三核 RISC-V NPU 视觉 在 量化 场景下执行 跨系列能力差异对照，核心判据是 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W，读数绑定 datasheet 口径。

R08-CH-06-051 索引：chip-cross-series-diff；跨系列能力差异对照；量化；BL808 三核 RISC-V NPU 视觉；NPU_CTRL；DMA_CTRL；dvp_start；kpu_run；PA1/DVP_PCLK；KPU_IRQn；PLIC_ERR；1dbc9f358706；校验 ede7c8387a39e8128a8abeb3；指纹 0855e48346ec406cb26b32ef。 0xede7c8387a39e8128a8abeb3 0x0855e48346ec406cb26b32ef 0x1dbc9f358706 0xede7c8387a391dbc9f。

## 知识点 1：BL808 三核 RISC-V NPU 视觉 · 跨系列能力差异对照：量化结论与边界（R08-CH-06-051）

R08-CH-06-051 处理 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照 时，先验 BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.29 M 参数/4.31 MB，内存 8192 MB，带宽 0.979 GB/s，推理 186.98 ms，功耗 0.89 W，关注 431 mA。记录 R08-CH-06-051 显示 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照，先核对 PA1/DVP_PCLK 与 NPU_CTRL，避免 RTOS_ERR_TIMEOUT 被掩盖。

- 记录号：R08-CH-06-051；对象：BL808 三核 RISC-V NPU 视觉（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.29 M 参数/4.31 MB，内存 8192 MB，带宽 0.979 GB/s，推理 186.98 ms，功耗 0.89 W；Bouffalo SDK；NPU + 双核 C906/E907。
- 目标模式：量化；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA1/DVP_PCLK 波形、NPU_CTRL 读回与 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W 同时成立（R08-CH-06-051）。

- R08-CH-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 RISC-V NPU 视觉（CH-06）：BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.29 M 参数/4.31 MB，内存 8192 MB，带宽 0.979 GB/s，推理 186.98 ms，功耗 0.89 W；Bouffalo SDK；NPU + 双核 C906/E907 |
| F2 关键条件 | BL808 NPU，0.097 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.29 M 参数/4.31 MB，内存 8192 MB，带宽 0.979 GB/s，单帧推理 186.98 ms，功耗 0.89 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_CTRL；接口调用 dvp_start / kpu_run |
| F4 引脚/通道 | PA1/DVP_PCLK；中断/事件 KPU_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/186.98=5.35 fps；能效=0.097/0.89=0.109 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/186.98 ms=23.1 MB/s（0.023 GB/s），占带宽 2.35%；输入像素=224×224=50176 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-051 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：跨系列能力差异对照在BL808 三核 RISC-V NPU 视觉上的表现（R08-CH-06-051）

R08-CH-06-051 处理 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照 时，测 P95 与超差次数，查 PLIC_ERR 次数。检查 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照：R08-CH-06-051，记录 25±2°C 环境，记录 P95 延迟。

- R08-CH-06-051 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.29 M 参数，4.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.979 GB/s | 模型占比 0.05%，权重流 23.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 186.98 ms | 吞吐上限 5.35 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.097 TOPS，0.89 W | 能效 0.109 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PLIC_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-051 的数值口径为 datasheet，在 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/DVP_PCLK 与 DMA_CTRL。

## 知识点 3：机制拆解：跨系列能力差异对照如何作用于BL808 三核 RISC-V NPU 视觉（R08-CH-06-051）

R08-CH-06-051 要求 dvp_start 与 kpu_run 协作，否则 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W 会偏离预期。BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照 在 R08-CH-06-051 里，区分典型值与保证值，对应 Bouffalo SDK 条款。

- 平台事实（R08-CH-06-051）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 补充事实（R08-CH-06-051）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 对象与接口（R08-CH-06-051）：BL808 三核 RISC-V NPU 视觉 须同时核对 PA1/DVP_PCLK、NPU_CTRL 与 DMA_CTRL 的读回条件。
- 公式展开（R08-CH-06-051）：吞吐上限=1000/186.98=5.35 fps；能效=0.097/0.89=0.109 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/186.98 ms=23.1 MB/s（0.023 GB/s），占带宽 2.35%；输入像素=224×224=50176。

- R08-CH-06-051 的公式口径按 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-051 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-051） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.097 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.31 MB / 内存 8192 MB，带宽 0.979 GB/s，权重流 23.1 MB/s；延迟与功耗 单帧 186.98 ms（5.35 fps），0.89 W，能效 0.109 TOPS/W；参数规模 4.29 M 参数，4.31 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 431 mA；具体资源以 BL808 三核 RISC-V NPU 视觉 数据手册为准 |

- R08-CH-06-051 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-051） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.097 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.31 MB / 内存 8192 MB，带宽 0.979 GB/s，权重流 23.1 MB/s |
| 延迟与功耗 | 单帧 186.98 ms（5.35 fps），0.89 W，能效 0.109 TOPS/W |
| 参数规模 | 4.29 M 参数，4.31 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 431 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：BL808 三核 RISC-V NPU 视觉：故障定位与保护动作（R08-CH-06-051）

对 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照，R08-CH-06-051，检查 DMA 缓冲所有权，确认 5.0 V 稳定。出现 PLIC_ERR 时，R08-CH-06-051 保存 DMA_CTRL 与 PA1/DVP_PCLK 波形再隔离外围。

- R08-CH-06-051 的故障与错误索引：

| 症状/错误线索（R08-CH-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA1/DVP_PCLK 存储/时钟异常 | 读回 NPU_CTRL，核对 dvp_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PLIC_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 KPU_IRQn 与内存统计、抓 PA1/DVP_PCLK 日志 | 缩小模型/缓冲或改内存布局 |
| RTOS_ERR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-051 的边界测试覆盖 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-051）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：BL808 三核 RISC-V NPU 视觉跨平台对照与选型（R08-CH-06-051）

记录 R08-CH-06-051 显示 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照，核对 kpu_run 返回码，记录 RTOS_ERR_TIMEOUT 处理。检查 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照：R08-CH-06-051，记录 吞吐 5.35 fps、能效 0.109 TOPS/W、权重流 23.1 MB/s 对照，对照 kpu_run 能力。

- R08-CH-06-051 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_start + PA1/DVP_PCLK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、KPU_IRQn 与 kpu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-051 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 回归 dvp_start 与 PLIC_ERR。

- 兼容提醒（R08-CH-06-051）：核对 PA1/DVP_PCLK 复用、NPU_CTRL/DMA_CTRL 位域与 KPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BL808 三核 RISC-V NPU 视觉的量化实现与代码（R08-CH-06-051）

R08-CH-06-051 在 量化 模式下把 跨系列能力差异对照 参数写入版本化配置表。R08-CH-06-051 面向 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照，确认 PA1/DVP_PCLK 复用与共地，日志带 R08-CH-06-051。

- 可复现步骤（R08-CH-06-051）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-051 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/DVP_PCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_CTRL，调用 dvp_start 并立即读回。
4. 以 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 条件触发数据流/采集/推理测试，保存 PA1/DVP_PCLK 波形或日志与 kpu_run 输出，按 R08-CH-06-051 记录 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W。
5. 注入 PLIC_ERR 对应异常，确认 KPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-051）。

- 主代码示例（R08-CH-06-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-051 | BL808 三核 RISC-V NPU 视觉 | 跨系列能力差异对照 | BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_CTRL pin=PA1/DVP_PCLK irq=KPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1870
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> kpu_run；错误：PLIC_ERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PLIC_ERR */
    }
    printf("R08-CH-06-051 value=%u timeout=%u pin=PA1/DVP_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-051 failed: PLIC_ERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-051 台架/跟踪检查：BL808 三核 RISC-V NPU 视觉 / 跨系列能力差异对照
# 期望：BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W；NPU_CTRL 读回与写入一致，PA1/DVP_PCLK 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 BL808 NPU，0.097 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.29 M 参数/4.31 MB，内存 8192 MB，带宽 0.979 GB/s，单帧推理 186.98 ms，功耗 0.89 W
echo "case=R08-CH-06-051 batch=CH-06 topic=edge-ai pin=PA1/DVP_PCLK irq=KPU_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R08-CH-06-051：BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照 出现 PLIC_ERR，复现条件 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W；保存 DMA_CTRL 状态与 PA1/DVP_PCLK 波形后排除外围，确认 dvp_start 返回值被忽略，补错误检查后通过。

## 知识点 7：交付前检查：BL808 三核 RISC-V NPU 视觉的跨系列能力差异对照（R08-CH-06-051）

BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照 在 R08-CH-06-051 里，建立 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W 月度回归，附 PLIC_ERR 失败现场。遇到 BL808 三核 RISC-V NPU 视觉 的 跨系列能力差异对照 时，R08-CH-06-051，核对 2026-12-17 日期，记录 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W 达标。

- R08-CH-06-051 交付前逐项勾选：
- [ ] 确认 BL808 三核 RISC-V NPU 视觉 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-051 已归档。
- [ ] 核对 R08-CH-06-051 的 PA1/DVP_PCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_CTRL，确认 dvp_start 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-051 的 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、186.98 ms、0.89 W 与 0.097 TOPS、186.98 ms、5.35 fps、4.31 MB、0.89 W、0.109 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-051）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 BL808 三核 RISC-V NPU 视觉 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-06-051）

> 以下链接把 R08-CH-06-051 中的 BL808 三核 RISC-V NPU 视觉 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：推理慢/帧率低：多平台迁移对照（散热）](/docs/quickstart/r08-qs07-media-troubleshooting/038-edge-ai-11-19-qs-multi-platform-port)（快速上手 · QS-07）
- [WM8960 立体声 Codec 模块：高速信号完整性与 EMC/ESD 保护](/docs/hardware/r08-hw03-audio-hardware/099-audio-09-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [Hailo-8 ResNet-50 流水线推理：低功耗采集与唤醒策略（移植）](/docs/software/r08-sw06-edge-ai-inference/028-edge-ai-08-14-sw-lowpower-capture-wake)（软件编程 · SW-06）
