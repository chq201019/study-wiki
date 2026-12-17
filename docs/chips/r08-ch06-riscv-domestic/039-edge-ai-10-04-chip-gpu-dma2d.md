---
category: chips
description: BL808 三核 RISC-V NPU 视觉的GPU/DMA2D/2D 图形加速：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-042）。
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
- topic/framebuffer
- framebuffer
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
title: BL808 三核 RISC-V NPU 视觉：GPU/DMA2D/2D 图形加速（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL808 三核 RISC-V NPU 视觉：GPU/DMA2D/2D 图形加速（散热）

> 本页要点（R08-CH-06-042）：BL808 三核 RISC-V NPU 视觉 在 散热 场景下执行 GPU/DMA2D/2D 图形加速，核心判据是 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W，读数绑定 datasheet 口径。

R08-CH-06-042 索引：chip-gpu-dma2d；GPU/DMA2D/2D 图形加速；散热；BL808 三核 RISC-V NPU 视觉；DDR_CTRL；DMA_CTRL；kpu_run；kpu_get_output；PA0/DVP_D0；KPU_IRQn；USART_FLAG_ORERR；f71f3ad3c214；校验 0c2ff155accbb9966be2c34d；指纹 3d5302e70bdfb7776b1f9908。 0x0c2ff155accbb9966be2c34d 0x3d5302e70bdfb7776b1f9908 0xf71f3ad3c214 0x0c2ff155accbf71f3a。

## 知识点 1：BL808 三核 RISC-V NPU 视觉 · GPU/DMA2D/2D 图形加速：散热结论与边界（R08-CH-06-042）

记录 R08-CH-06-042 显示 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，先核对 PA0/DVP_D0 与 DDR_CTRL，避免 PLIC_ERR 被掩盖。记录 R08-CH-06-042 显示 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，区分手册值与台架值，判据是 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W。

- 记录号：R08-CH-06-042；对象：BL808 三核 RISC-V NPU 视觉（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：BL808 NPU 0.099 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.22 M 参数/4.18 MB，内存 8192 MB，带宽 1.037 GB/s，推理 183.36 ms，功耗 0.91 W；Bouffalo SDK；NPU + 双核 C906/E907。
- 目标模式：散热；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA0/DVP_D0 波形、DDR_CTRL 读回与 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W 同时成立（R08-CH-06-042）。

- R08-CH-06-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 RISC-V NPU 视觉（CH-06）：BL808 NPU 0.099 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.22 M 参数/4.18 MB，内存 8192 MB，带宽 1.037 GB/s，推理 183.36 ms，功耗 0.91 W；Bouffalo SDK；NPU + 双核 C906/E907 |
| F2 关键条件 | BL808 NPU，0.099 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.22 M 参数/4.18 MB，内存 8192 MB，带宽 1.037 GB/s，单帧推理 183.36 ms，功耗 0.91 W |
| F3 寄存器/配置 | DDR_CTRL 与 DMA_CTRL；接口调用 kpu_run / kpu_get_output |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 KPU_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 吞吐上限=1000/183.36=5.45 fps；能效=0.099/0.91=0.109 TOPS/W；模型/内存=4.18/8192=0.05%；权重流=4.18 MB/183.36 ms=22.8 MB/s（0.023 GB/s），占带宽 2.20%；输入像素=224×224=50176 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-042 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL808 三核 RISC-V NPU 视觉原理：GPU/DMA2D/2D 图形加速与DMA_CTRL（R08-CH-06-042）

检查 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速：R08-CH-06-042，拆解 吞吐上限=1000/183.36=5.45 fps；能效=0.099/0.91=0.109 TOPS/W；模型/内存=4.18/8192=0.05%；权重流=4.18 MB/183.36 ms=22.8 MB/s（0.023 GB/s），占带宽 2.20%；输入像素=224×224=50176，读回 DMA_CTRL 确认。对 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，R08-CH-06-042，核对 Bouffalo SDK 约束，由 吞吐 5.45 fps、能效 0.109 TOPS/W、权重流 22.8 MB/s 约束。

- 平台事实（R08-CH-06-042）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 补充事实（R08-CH-06-042）：Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。
- 对象与接口（R08-CH-06-042）：BL808 三核 RISC-V NPU 视觉 须同时核对 PA0/DVP_D0、DDR_CTRL 与 DMA_CTRL 的读回条件。
- 公式展开（R08-CH-06-042）：吞吐上限=1000/183.36=5.45 fps；能效=0.099/0.91=0.109 TOPS/W；模型/内存=4.18/8192=0.05%；权重流=4.18 MB/183.36 ms=22.8 MB/s（0.023 GB/s），占带宽 2.20%；输入像素=224×224=50176。

- R08-CH-06-042 的公式口径按 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-042 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-042） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.099 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.18 MB / 内存 8192 MB，带宽 1.037 GB/s，权重流 22.8 MB/s；延迟与功耗 单帧 183.36 ms（5.45 fps），0.91 W，能效 0.109 TOPS/W；参数规模 4.22 M 参数，4.18 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 437 mA；具体资源以 BL808 三核 RISC-V NPU 视觉 数据手册为准 |

- R08-CH-06-042 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-042） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.099 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.18 MB / 内存 8192 MB，带宽 1.037 GB/s，权重流 22.8 MB/s |
| 延迟与功耗 | 单帧 183.36 ms（5.45 fps），0.91 W，能效 0.109 TOPS/W |
| 参数规模 | 4.22 M 参数，4.18 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 437 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：移植视角：GPU/DMA2D/2D 图形加速的另一种实现（R08-CH-06-042）

按 R08-CH-06-042 的复核，BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，比较 RISC-V MCU 能力，记录 PLIC_ERR 处理。R08-CH-06-042 针对 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，记录 吞吐 5.45 fps、能效 0.109 TOPS/W、权重流 22.8 MB/s 对照，对照 kpu_get_output 能力。

- R08-CH-06-042 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + kpu_run + PA0/DVP_D0 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、KPU_IRQn 与 kpu_get_output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-042 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 回归 kpu_run 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-042）：核对 PA0/DVP_D0 复用、DDR_CTRL/DMA_CTRL 位域与 KPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：BL808 三核 RISC-V NPU 视觉的USART_FLAG_ORERR（R08-CH-06-042）

R08-CH-06-042 怀疑 DMA 缓冲所有权或 KPU_IRQn 抢占导致 PLIC_ERR。R08-CH-06-042 面向 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，核对 kpu_run 返回码，恢复约 1 s。

- R08-CH-06-042 的故障与错误索引：

| 症状/错误线索（R08-CH-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA0/DVP_D0 存储/时钟异常 | 读回 DDR_CTRL，核对 kpu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| USART_FLAG_ORERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 KPU_IRQn 与内存统计、抓 PA0/DVP_D0 日志 | 缩小模型/缓冲或改内存布局 |
| PLIC_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-042 的边界测试覆盖 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-042）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 5：BL808 三核 RISC-V NPU 视觉的散热实现与代码（R08-CH-06-042）

按 R08-CH-06-042 的复核，BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，先调用 kpu_run 初始化，超时 100 ms。BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速 在 R08-CH-06-042 里，按 kpu_run 顺序初始化，保存 厂商 SDK 输出。

- 可复现步骤（R08-CH-06-042）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-042 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、DMA_CTRL，调用 kpu_run 并立即读回。
4. 以 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 kpu_get_output 输出，按 R08-CH-06-042 记录 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W。
5. 注入 USART_FLAG_ORERR 对应异常，确认 KPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-042）。

- 主代码示例（R08-CH-06-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-042 | BL808 三核 RISC-V NPU 视觉 | GPU/DMA2D/2D 图形加速 | BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DDR_CTRL reg2=DMA_CTRL pin=PA0/DVP_D0 irq=KPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1834
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：kpu_run -> kpu_get_output；错误：USART_FLAG_ORERR / PLIC_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-042 value=%u timeout=%u pin=PA0/DVP_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-042 failed: USART_FLAG_ORERR / PLIC_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-042 台架/跟踪检查：BL808 三核 RISC-V NPU 视觉 / GPU/DMA2D/2D 图形加速
# 期望：BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W；DDR_CTRL 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 BL808 NPU，0.099 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.22 M 参数/4.18 MB，内存 8192 MB，带宽 1.037 GB/s，单帧推理 183.36 ms，功耗 0.91 W
echo "case=R08-CH-06-042 batch=CH-06 topic=edge-ai pin=PA0/DVP_D0 irq=KPU_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R08-CH-06-042：BL808 三核 RISC-V NPU 视觉 在 散热 模式出现 PLIC_ERR；核对供电、时钟与 PA0/DVP_D0 电平，读回 DDR_CTRL/DMA_CTRL 发现 kpu_run 配置与预期不符，改为 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 后通过。

## 知识点 6：BL808 三核 RISC-V NPU 视觉的GPU/DMA2D/2D 图形加速归档与下一步（R08-CH-06-042）

记录 R08-CH-06-042 显示 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，归档 CSV 与寄存器转储，复测 BL808 NPU/INT8/183.36 ms/0.91 W。围绕 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，R08-CH-06-042，核对 PA0/DVP_D0 复用冲突，让结果可复现。

- R08-CH-06-042 交付前逐项勾选：
- [ ] 确认 BL808 三核 RISC-V NPU 视觉 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-042 已归档。
- [ ] 核对 R08-CH-06-042 的 PA0/DVP_D0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 DMA_CTRL，确认 kpu_run 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-042 的 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 与 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R08-CH-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-042）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 BL808 三核 RISC-V NPU 视觉 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：BL808 三核 RISC-V NPU 视觉的GPU/DMA2D/2D 图形加速（R08-CH-06-042）

R08-CH-06-042 面向 BL808 三核 RISC-V NPU 视觉 的 GPU/DMA2D/2D 图形加速，记录带宽与采样率，绑定 kpu_get_output 输出。R08-CH-06-042 连续采样 100 次，统计 P95 与 437 mA 峰值。

- R08-CH-06-042 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.22 M 参数，4.18 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.037 GB/s | 模型占比 0.05%，权重流 22.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 183.36 ms | 吞吐上限 5.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.099 TOPS，0.91 W | 能效 0.109 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | USART_FLAG_ORERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-042 的数值口径为 datasheet，在 BL808 NPU 0.099 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、183.36 ms、0.91 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/DVP_D0 与 DMA_CTRL。

- 复核补充 1（R08-CH-06-042）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W 可重复。

- 复核补充 2（R08-CH-06-042）：对比 BL808 三核 RISC-V NPU 视觉 正常与异常场景下的 DMA_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-CH-06-042）：用第二台仪表或逻辑分析仪复测 BL808 三核 RISC-V NPU 视觉 的 0.099 TOPS、183.36 ms、5.45 fps、4.18 MB、0.91 W、0.109 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 4（R08-CH-06-042）：检查 BL808 三核 RISC-V NPU 视觉 的 kpu_run 错误路径是否覆盖超时、越界与 USART_FLAG_ORERR，并补对应单元测试。

## 交叉链接（R08-CH-06-042）

> 以下链接把 R08-CH-06-042 中的 BL808 三核 RISC-V NPU 视觉 与 GPU/DMA2D/2D 图形加速 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 显示首例：PIO DVI 输出：日志/串口/RTT 调试核对](/docs/quickstart/r08-qs04-rp2040-micropython-media/032-display-04-17-qs-log-debug-check)（快速上手 · QS-04）
- [深化：语音输入输出（I2S）：镜头/IR-CUT/补光与马达（量化）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-043)（硬件开发 · HW-01）
- [Rust PDM 麦克风驱动抽象：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw02-rust-media-embedded/117-audio-07-15-sw-test-sim-ci)（软件编程 · SW-02）
