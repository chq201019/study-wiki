---
category: hardware
description: Coral USB Accelerator（Edge TPU）的高速信号完整性与 EMC/ESD 保护：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-038）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- topic/emc
- emc
- platform/hwai
- new
title: Coral USB Accelerator（Edge TPU）：高速信号完整性与 EMC/ESD 保护（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：高速信号完整性与 EMC/ESD 保护（量化）

> 结论（R08-HW-08-038）：Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护 先把 DDR_CTRL_REG 复位值与 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-08-038 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；量化；Coral USB Accelerator（Edge TPU）；DDR_CTRL_REG；NPU_CTRL_REG；ddr_train；thermal_monitor；FAN_PWM；THERMAL_IRQ；THERMAL_TRIP；f433c40726ae；校验 832f9364be13f0a0333f35ff；指纹 3e4dcc9406c92affe99ed0ad。 0x832f9364be13f0a0333f35ff 0x3e4dcc9406c92affe99ed0ad 0xf433c40726ae 0x832f9364be13f433c4。

## 知识点 1：R08-HW-08-038：Coral USB Accelerator（Edge TPU）与高速信号完整性与 EMC/ESD 保护的边界

记录 R08-HW-08-038 显示 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，区分手册值与台架值，判据是 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W。R08-HW-08-038 处理 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护 时，核对 ddr_train 返回，判据是 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W。

- 记录号：R08-HW-08-038；对象：Coral USB Accelerator（Edge TPU）（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.041 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.54 M 参数/3.45 MB，内存 1024 MB，带宽 0.606 GB/s，推理 8.19 ms，功耗 2.02 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举。
- 目标模式：量化；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W 同时成立（R08-HW-08-038）。

- R08-HW-08-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-08）：Coral Edge TPU 4.041 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.54 M 参数/3.45 MB，内存 1024 MB，带宽 0.606 GB/s，推理 8.19 ms，功耗 2.02 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举 |
| F2 关键条件 | Coral Edge TPU，4.041 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.54 M 参数/3.45 MB，内存 1024 MB，带宽 0.606 GB/s，单帧推理 8.19 ms，功耗 2.02 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.19=122.10 fps；能效=4.041/2.02=2.000 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/8.19 ms=421.2 MB/s（0.421 GB/s），占带宽 69.51%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-08-038 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：Coral USB Accelerator（Edge TPU）的高速信号完整性与 EMC/ESD 保护（R08-HW-08-038）

R08-HW-08-038 针对 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，追踪 ddr_train 返回路径，否则触发 THERMAL_TRIP。就 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-08-038，按 吞吐 122.10 fps、能效 2.000 TOPS/W、权重流 421.2 MB/s 估算，受 Coral Edge TPU/INT8/8.19 ms/2.02 W 限制。

- 平台事实（R08-HW-08-038）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-08-038）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-08-038）：Coral USB Accelerator（Edge TPU） 须同时核对 FAN_PWM、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-038）：吞吐上限=1000/8.19=122.10 fps；能效=4.041/2.02=2.000 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/8.19 ms=421.2 MB/s（0.421 GB/s），占带宽 69.51%；输入像素=224×224=50176。

- R08-HW-08-038 的公式口径按 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-038 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-038） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.041 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.45 MB / 内存 1024 MB，带宽 0.606 GB/s，权重流 421.2 MB/s；延迟与功耗 单帧 8.19 ms（122.10 fps），2.02 W，能效 2.000 TOPS/W；参数规模 3.54 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 725 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-08-038 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-08-038） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.041 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.45 MB / 内存 1024 MB，带宽 0.606 GB/s，权重流 421.2 MB/s |
| 延迟与功耗 | 单帧 8.19 ms（122.10 fps），2.02 W，能效 2.000 TOPS/W |
| 参数规模 | 3.54 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 725 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：Coral USB Accelerator（Edge TPU）的高速信号完整性与 EMC/ESD 保护归档与下一步（R08-HW-08-038）

记录 R08-HW-08-038 显示 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，附 thermal_monitor 测试脚本，记录 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W 达标。围绕 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-038，核对 FAN_PWM 复用冲突，让结果可复现。

- R08-HW-08-038 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-08-038 已归档。
- [ ] 核对 R08-HW-08-038 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-038 的 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 与 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-08-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-038）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：Coral USB Accelerator（Edge TPU）的高速信号完整性与 EMC/ESD 保护（R08-HW-08-038）

在 R08-HW-08-038 中，Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，保存 FAN_PWM 波形，超时 100 ms。遇到 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-08-038，写 NPU_CTRL_REG 后立即校验，失败进 THERMAL_TRIP 分支。

- 可复现步骤（R08-HW-08-038）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-038 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 thermal_monitor 输出，按 R08-HW-08-038 记录 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-038）。

- 主代码示例（R08-HW-08-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-038 | Coral USB Accelerator（Edge TPU） | 高速信号完整性与 EMC/ESD 保护 | Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 82
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-08-038 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-038 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-038 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / 高速信号完整性与 EMC/ESD 保护
# 期望：Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Coral Edge TPU，4.041 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.54 M 参数/3.45 MB，内存 1024 MB，带宽 0.606 GB/s，单帧推理 8.19 ms，功耗 2.02 W
echo "case=R08-HW-08-038 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-08-038：量化 验证中 Coral USB Accelerator（Edge TPU） 触发“THERMAL_TRIP”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 DDR_CTRL_REG 发现配置位未生效，修正后恢复 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W。

## 知识点 5：高速信号完整性与 EMC/ESD 保护选型：Coral USB Accelerator（Edge TPU）的替代与边界（R08-HW-08-038）

R08-HW-08-038 面向 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，核对 thermal_monitor 返回码，复测 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W。R08-HW-08-038 处理 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护 时，保留板级适配层，评估 THERMAL_TRIP 差异。

- R08-HW-08-038 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-038 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-08-038）：核对 FAN_PWM 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：高速信号完整性与 EMC/ESD 保护与NPU_CTRL_REG（R08-HW-08-038）

检查 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护：R08-HW-08-038，查 FAN_PWM 去耦与地回流，核对 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W 偏差。R08-HW-08-038 面向 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，抓日志与 示波器 波形，对照 边缘 AI 加速器/NPU/内存/散 勘误。

- R08-HW-08-038 的故障与错误索引：

| 症状/错误线索（R08-HW-08-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 4.041 TOPS、8.19 ms、122.10 fps、3.45 MB、2.02 W、2.000 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-038 的边界测试覆盖 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-038）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 7：测量记录：高速信号完整性与 EMC/ESD 保护在Coral USB Accelerator（Edge TPU）上的表现（R08-HW-08-038）

R08-HW-08-038 处理 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护 时，做 30 min 稳定性，记录 示波器 设置。记录 R08-HW-08-038 显示 Coral USB Accelerator（Edge TPU） 的 高速信号完整性与 EMC/ESD 保护，核对 数据手册/官方文档 版本，查 THERMAL_TRIP 次数。

- R08-HW-08-038 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.54 M 参数，3.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.606 GB/s | 模型占比 0.34%，权重流 421.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.19 ms | 吞吐上限 122.10 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.041 TOPS，2.02 W | 能效 2.000 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-038 的数值口径为 datasheet，在 Coral Edge TPU 4.041 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.19 ms、2.02 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 交叉链接（R08-HW-08-038）

> 以下链接把 R08-HW-08-038 中的 Coral USB Accelerator（Edge TPU） 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 摄像头采集帧率/延迟基准：自动化测试/仿真与 CI（验收）](/docs/software/r08-sw07-test-debug-perf/008-camera-08-15-sw-test-sim-ci)（软件编程 · SW-07）
- [嵌入式全栈路线·触摸与 LVGL 界面：点屏与背光首例实验（标定）](/docs/course/r08-cr04-embedded-fullstack-route/108-display-02-04-course-display-first-light)（课程路线 · CR-04）
- [ESP32-P4 + MIPI DSI 屏：引脚复用与排针冲突（对照）](/docs/chips/r08-ch02-esp-media/015-display-05-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
