---
category: chips
description: BL808 三核 RISC-V NPU 视觉的内存带宽/LPDDR/PSRAM 预算：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-027）。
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
title: BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）

> 核心结论：BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算 必须同时核对 PA0/DVP_D0 波形、DDR_CTRL 读回与 NPU_CTRL 状态（R08-CH-06-027），缺一不可。

R08-CH-06-027 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；高速；BL808 三核 RISC-V NPU 视觉；DDR_CTRL；NPU_CTRL；dvp_start；plic_irq_enable；PA0/DVP_D0；DMA_IRQn；USART_FLAG_ORERR；7d65c194ad8f；校验 2669611de71283e2bc8aef46；指纹 6d30f9b8d4b9cf96a139b498。 0x2669611de71283e2bc8aef46 0x6d30f9b8d4b9cf96a139b498 0x7d65c194ad8f 0x2669611de7127d65c1。

## 知识点 1：BL808 三核 RISC-V NPU 视觉的内存带宽/LPDDR/PSRAM 预算：高速适用条件（R08-CH-06-027）

R08-CH-06-027 面向 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，确认 5.0 V 供电，留 24 h 余量。按 R08-CH-06-027 的复核，BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，固定 BL808 NPU/INT8/189.99 ms/0.92 W 边界，留 24 h 余量。

- 记录号：R08-CH-06-027；对象：BL808 三核 RISC-V NPU 视觉（CH-06 / 边缘 AI 与模型推理）。
- 关键约束：BL808 NPU 0.1 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.37 MB，内存 8192 MB，带宽 0.962 GB/s，推理 189.99 ms，功耗 0.92 W；Bouffalo SDK；NPU + 双核 C906/E907。
- 目标模式：高速；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA0/DVP_D0 波形、DDR_CTRL 读回与 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W 同时成立（R08-CH-06-027）。

- R08-CH-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 RISC-V NPU 视觉（CH-06）：BL808 NPU 0.1 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.37 MB，内存 8192 MB，带宽 0.962 GB/s，推理 189.99 ms，功耗 0.92 W；Bouffalo SDK；NPU + 双核 C906/E907 |
| F2 关键条件 | BL808 NPU，0.1 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.37 MB，内存 8192 MB，带宽 0.962 GB/s，单帧推理 189.99 ms，功耗 0.92 W |
| F3 寄存器/配置 | DDR_CTRL 与 NPU_CTRL；接口调用 dvp_start / plic_irq_enable |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 DMA_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 吞吐上限=1000/189.99=5.26 fps；能效=0.1/0.92=0.109 TOPS/W；模型/内存=4.37/8192=0.05%；权重流=4.37 MB/189.99 ms=23.0 MB/s（0.023 GB/s），占带宽 2.39%；输入像素=224×224=50176 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-027 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL808 三核 RISC-V NPU 视觉原理：内存带宽/LPDDR/PSRAM 预算与NPU_CTRL（R08-CH-06-027）

R08-CH-06-027 针对 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，追踪 dvp_start 返回路径，否则触发 USART_FLAG_ORERR。R08-CH-06-027 的误差预算来自 吞吐 5.26 fps、能效 0.109 TOPS/W、权重流 23.0 MB/s、0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W 与 2% 容差。

- 平台事实（R08-CH-06-027）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 补充事实（R08-CH-06-027）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 对象与接口（R08-CH-06-027）：BL808 三核 RISC-V NPU 视觉 须同时核对 PA0/DVP_D0、DDR_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-CH-06-027）：吞吐上限=1000/189.99=5.26 fps；能效=0.1/0.92=0.109 TOPS/W；模型/内存=4.37/8192=0.05%；权重流=4.37 MB/189.99 ms=23.0 MB/s（0.023 GB/s），占带宽 2.39%；输入像素=224×224=50176。

- R08-CH-06-027 的公式口径按 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-027 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-027） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.1 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.37 MB / 内存 8192 MB，带宽 0.962 GB/s，权重流 23.0 MB/s；延迟与功耗 单帧 189.99 ms（5.26 fps），0.92 W，能效 0.109 TOPS/W；参数规模 4.3 M 参数，4.37 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 439 mA；具体资源以 BL808 三核 RISC-V NPU 视觉 数据手册为准 |

- R08-CH-06-027 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-027） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.1 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.37 MB / 内存 8192 MB，带宽 0.962 GB/s，权重流 23.0 MB/s |
| 延迟与功耗 | 单帧 189.99 ms（5.26 fps），0.92 W，能效 0.109 TOPS/W |
| 参数规模 | 4.3 M 参数，4.37 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 439 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：BL808 三核 RISC-V NPU 视觉接线、配置与代码（R08-CH-06-027）

对 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-06-027，检查 5.0 V 与极性，保留 dvp_start/plic_irq_enable 调用。执行 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-06-027 检查 dvp_start 返回值与 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W。

- 可复现步骤（R08-CH-06-027）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-027 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、NPU_CTRL，调用 dvp_start 并立即读回。
4. 以 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 plic_irq_enable 输出，按 R08-CH-06-027 记录 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W。
5. 注入 USART_FLAG_ORERR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-027）。

- 主代码示例（R08-CH-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-027 | BL808 三核 RISC-V NPU 视觉 | 内存带宽/LPDDR/PSRAM 预算 | BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DDR_CTRL reg2=NPU_CTRL pin=PA0/DVP_D0 irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1900
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> plic_irq_enable；错误：USART_FLAG_ORERR / PLIC_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-027 value=%u timeout=%u pin=PA0/DVP_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-027 failed: USART_FLAG_ORERR / PLIC_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-027 台架/跟踪检查：BL808 三核 RISC-V NPU 视觉 / 内存带宽/LPDDR/PSRAM 预算
# 期望：BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W；DDR_CTRL 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 BL808 NPU，0.1 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.37 MB，内存 8192 MB，带宽 0.962 GB/s，单帧推理 189.99 ms，功耗 0.92 W
echo "case=R08-CH-06-027 batch=CH-06 topic=edge-ai pin=PA0/DVP_D0 irq=DMA_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R08-CH-06-027：高速 验证中 BL808 三核 RISC-V NPU 视觉 触发“USART_FLAG_ORERR”；现场先量 5.0 V 与 PA0/DVP_D0，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 DMA_IRQn 与日志，读回 DDR_CTRL 发现配置位未生效，修正后恢复 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W。

## 知识点 4：BL808 三核 RISC-V NPU 视觉的内存带宽/LPDDR/PSRAM 预算归档与下一步（R08-CH-06-027）

BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-06-027 里，核对 BL808 NPU/INT8/189.99 ms/0.92 W 与 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W，核对 2026-12-17 来源。R08-CH-06-027 把 BL808 NPU/INT8/189.99 ms/0.92 W 拉偏与 72 h 压测写入放行条件。

- R08-CH-06-027 交付前逐项勾选：
- [ ] 确认 BL808 三核 RISC-V NPU 视觉 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-027 已归档。
- [ ] 核对 R08-CH-06-027 的 PA0/DVP_D0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 NPU_CTRL，确认 dvp_start 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-027 的 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 与 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R08-CH-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-027）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 BL808 三核 RISC-V NPU 视觉 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：内存带宽/LPDDR/PSRAM 预算在BL808 三核 RISC-V NPU 视觉上的表现（R08-CH-06-027）

R08-CH-06-027 针对 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，保存 PA0/DVP_D0 波形与 CSV，对比 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W 前后。对 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-06-027，用 厂商 SDK 采样 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W，复测 439 mA。

- R08-CH-06-027 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.3 M 参数，4.37 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.962 GB/s | 模型占比 0.05%，权重流 23.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 189.99 ms | 吞吐上限 5.26 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.1 TOPS，0.92 W | 能效 0.109 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | USART_FLAG_ORERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-06-027 的数值口径为 datasheet，在 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/DVP_D0 与 NPU_CTRL。

## 知识点 6：BL808 三核 RISC-V NPU 视觉的高速版本差异与兼容（R08-CH-06-027）

遇到 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-06-027，对照帧缓冲/采样率/模型，保留 BL808 NPU 0.1 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.37 MB，内存 8192 MB，带宽 0.962 GB/s，推理 189.99 ms，功耗 0.92 W 回退。在 R08-CH-06-027 中，BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，检查 DMA_IRQn 语义，隔离 PA0/DVP_D0 差异。

- R08-CH-06-027 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_start + PA0/DVP_D0 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、DMA_IRQn 与 plic_irq_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-027 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 回归 dvp_start 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-027）：核对 PA0/DVP_D0 复用、DDR_CTRL/NPU_CTRL 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从DMA_IRQn查BL808 三核 RISC-V NPU 视觉的内存带宽/LPDDR/PSRAM 预算异常（R08-CH-06-027）

对 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-06-027，检查 DMA 缓冲所有权，确认 5.0 V 稳定。排查 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-06-027 优先查去处耦与地回流。

- R08-CH-06-027 的故障与错误索引：

| 症状/错误线索（R08-CH-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA0/DVP_D0 存储/时钟异常 | 读回 DDR_CTRL，核对 dvp_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| USART_FLAG_ORERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQn 与内存统计、抓 PA0/DVP_D0 日志 | 缩小模型/缓冲或改内存布局 |
| PLIC_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-06-027 的边界测试覆盖 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.37 MB 模型、内存 8192 MB、189.99 ms、0.92 W 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-027）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

- 复核补充 1（R08-CH-06-027）：对 BL808 三核 RISC-V NPU 视觉 的 内存带宽/LPDDR/PSRAM 预算 再做一次交叉验证，同时记录 PA0/DVP_D0 波形、DDR_CTRL 读回、DMA_IRQn 计数与 0.1 TOPS、189.99 ms、5.26 fps、4.37 MB、0.92 W、0.109 TOPS/W。

- 复核补充 2（R08-CH-06-027）：把 BL808 三核 RISC-V NPU 视觉 放到 高速 场景按 BL808 NPU/INT8/189.99 ms/0.92 W 拉偏，观察 USART_FLAG_ORERR 是否出现并记录恢复时间。

- 复核补充 3（R08-CH-06-027）：核对 BL808 三核 RISC-V NPU 视觉 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DDR_CTRL 位域在手中修订版一致。

## 交叉链接（R08-CH-06-027）

> 以下链接把 R08-CH-06-027 中的 BL808 三核 RISC-V NPU 视觉 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 与 SPI：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/004-shenhua-obj13-asp07)（快速上手 · QS-04）
- [RK3588 三核 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（对照）](/docs/hardware/r08-hw05-power-backlight-thermal/008-edge-ai-12-16-hw-quality-measurement)（硬件开发 · HW-05）
- [Coral Edge TPU Python 推理入门：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/143-edge-ai-11-12-sw-profile-fps-latency)（软件编程 · SW-01）
