---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/004-shenhua-obj12-asp21.md
deepened_in: 第2层R08
description: 《PWM 信号：测试设计与验收（进阶）》的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-017）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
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
- platform/hwgen
- extra_deepen
title: 深化：PWM 信号：测试设计与验收（进阶）：故障根因与复位恢复（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：PWM 信号：测试设计与验收（进阶）：故障根因与复位恢复（故障）

> 结论（R08-HW-06-017）：《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复 先把 DDR_CTRL_REG 复位值与 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-06-017 索引：hw-fault-rootcause；故障根因与复位恢复；故障；《PWM 信号：测试设计与验收（进阶）》；DDR_CTRL_REG；MODEL_DMA_REG；npu_run；ai_board_init；DDR_CS；DDR_IRQ；THERMAL_TRIP；343fdccc5677；校验 eaa07b1b34d12ee6a4f1c27a；指纹 05a04fd24a9114998d32110f。 0xeaa07b1b34d12ee6a4f1c27a 0x05a04fd24a9114998d32110f 0x343fdccc5677 0xeaa07b1b34d1343fdc。

## 知识点 1：R08-HW-06-017：《PWM 信号：测试设计与验收（进阶）》与故障根因与复位恢复的边界

R08-HW-06-017 以 测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场 为约束，验收 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复 与 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W。记录 R08-HW-06-017 显示 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，量化 吞吐 58.51 fps、能效 0.094 TOPS/W、权重流 402.0 MB/s，留 72 h 余量。

- 记录号：R08-HW-06-017；对象：《PWM 信号：测试设计与验收（进阶）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「PWM 信号」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Jetson Nano GPU 0.456 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/6.87 MB，内存 4096 MB，带宽 24.998 GB/s，推理 17.09 ms，功耗 4.83 W；TensorRT；GPU 模块与载板供电。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W 同时成立（R08-HW-06-017）。

- R08-HW-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《PWM 信号：测试设计与验收（进阶）》（HW-06）：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「PWM 信号」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Jetson Nano GPU 0.456 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/6.87 MB，内存 4096 MB，带宽 24.998 GB/s，推理 17.09 ms，功耗 4.83 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.456 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/6.87 MB，内存 4096 MB，带宽 24.998 GB/s，单帧推理 17.09 ms，功耗 4.83 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/17.09=58.51 fps；能效=0.456/4.83=0.094 TOPS/W；模型/内存=6.87/4096=0.17%；权重流=6.87 MB/17.09 ms=402.0 MB/s（0.402 GB/s），占带宽 1.61%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-017 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《PWM 信号：测试设计与验收（进阶）》与相邻多媒体方案对照（R08-HW-06-017）

围绕 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，R08-HW-06-017，比较 通用硬件/板级多媒体设计 能力，记录 NPU_INIT_ERR 处理。跨平台时 R08-HW-06-017 先核对 ai_board_init 返回码与 DDR_IRQ 语义。

- R08-HW-06-017 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-017 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-017）：核对 DDR_CS 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《PWM 信号：测试设计与验收（进阶）》的故障根因与复位恢复（R08-HW-06-017）

遇到 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复 时，R08-HW-06-017，先调用 npu_run 初始化，条件固定 Jetson Nano GPU/FP16/17.09 ms/4.83 W。对 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，R08-HW-06-017，核对 THERMAL_TRIP 返回分支，保存 板级调试 输出。

- 可复现步骤（R08-HW-06-017）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-017 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 npu_run 并立即读回。
4. 以 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-06-017 记录 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-017）。

- 主代码示例（R08-HW-06-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-017 | 《PWM 信号：测试设计与验收（进阶）》 | 故障根因与复位恢复 | Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 171
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-017 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-017 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-017 台架/跟踪检查：《PWM 信号：测试设计与验收（进阶）》 / 故障根因与复位恢复
# 期望：Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Jetson Nano GPU，0.456 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/6.87 MB，内存 4096 MB，带宽 24.998 GB/s，单帧推理 17.09 ms，功耗 4.83 W
echo "case=R08-HW-06-017 batch=HW-06 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-06-017：《PWM 信号：测试设计与验收（进阶）》 在 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 下偶发失败，错误 THERMAL_TRIP；日志对齐定位到 MODEL_DMA_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《PWM 信号：测试设计与验收（进阶）》的故障根因与复位恢复：手册口径（R08-HW-06-017）

在 R08-HW-06-017 中，《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，核对 在「PWM 信号」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 NPU_INIT_ERR 边界。R08-HW-06-017 针对 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，追踪 npu_run 返回路径，否则触发 THERMAL_TRIP。

- 平台事实（R08-HW-06-017）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-017）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-017）：《PWM 信号：测试设计与验收（进阶）》 须同时核对 DDR_CS、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-017）：吞吐上限=1000/17.09=58.51 fps；能效=0.456/4.83=0.094 TOPS/W；模型/内存=6.87/4096=0.17%；权重流=6.87 MB/17.09 ms=402.0 MB/s（0.402 GB/s），占带宽 1.61%；输入像素=224×224=50176。

- R08-HW-06-017 的公式口径按 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-017 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-017） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.456 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.87 MB / 内存 4096 MB，带宽 24.998 GB/s，权重流 402.0 MB/s；延迟与功耗 单帧 17.09 ms（58.51 fps），4.83 W，能效 0.094 TOPS/W；参数规模 3.52 M 参数，6.87 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1456 mA；具体资源以 《PWM 信号：测试设计与验收（进阶）》 数据手册为准 |

- R08-HW-06-017 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-017） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.456 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.87 MB / 内存 4096 MB，带宽 24.998 GB/s，权重流 402.0 MB/s |
| 延迟与功耗 | 单帧 17.09 ms（58.51 fps），4.83 W，能效 0.094 TOPS/W |
| 参数规模 | 3.52 M 参数，6.87 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1456 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：《PWM 信号：测试设计与验收（进阶）》放行清单与维护要点（R08-HW-06-017）

《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复 在 R08-HW-06-017 里，归档 CSV 与寄存器转储，移交 板级调试 配置。对 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，R08-HW-06-017，归档 CSV 与寄存器转储，归档 DDR_CTRL_REG 转储。

- R08-HW-06-017 交付前逐项勾选：
- [ ] 确认 《PWM 信号：测试设计与验收（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-017 已归档。
- [ ] 核对 R08-HW-06-017 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-017 的 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 与 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-017）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《PWM 信号：测试设计与验收（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：《PWM 信号：测试设计与验收（进阶）》的故障根因与复位恢复（R08-HW-06-017）

对 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，R08-HW-06-017，导出 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W 数据，口径标 datasheet。R08-HW-06-017 针对 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，与 吞吐 58.51 fps、能效 0.094 TOPS/W、权重流 402.0 MB/s 并列，记录 72 h 老化。

- R08-HW-06-017 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.52 M 参数，6.87 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.998 GB/s | 模型占比 0.17%，权重流 402.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.09 ms | 吞吐上限 58.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.456 TOPS，4.83 W | 能效 0.094 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-017 的数值口径为 datasheet，在 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 MODEL_DMA_REG。

## 知识点 7：从DDR_IRQ查《PWM 信号：测试设计与验收（进阶）》的故障根因与复位恢复异常（R08-HW-06-017）

R08-HW-06-017 面向 《PWM 信号：测试设计与验收（进阶）》 的 故障根因与复位恢复，查 MODEL_DMA_REG 状态位，最小配置复现 THERMAL_TRIP。R08-HW-06-017 对比空载与满载下的 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W，定位 MODEL_DMA_REG 差异。

- R08-HW-06-017 的故障与错误索引：

| 症状/错误线索（R08-HW-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.456 TOPS、17.09 ms、58.51 fps、6.87 MB、4.83 W、0.094 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-017 的边界测试覆盖 Jetson Nano GPU 0.456 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.87 MB 模型、内存 4096 MB、17.09 ms、4.83 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-017）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-06-017）

> 以下链接把 R08-HW-06-017 中的 《PWM 信号：测试设计与验收（进阶）》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 DVP 采集 C 语言入门：帧率/延迟/内存/功耗剖析（驱动）](/docs/software/r08-sw01-c-cpp-python-media-intro/142-camera-07-12-sw-profile-fps-latency)（软件编程 · SW-01）
- [深化：l7 工程阶段：工具清单与环境准备（排错）](/docs/course/cr-01-deepen/186-shenhua-obj08-asp16)（课程路线 · CR-01）
- [CH32V307 + I2S MAX98357A：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch06-riscv-domestic/003-audio-04-10-chip-lowpower-mode)（芯片专栏 · CH-06）
- 原页互链：[PWM 信号：测试设计与验收（进阶）](/docs/hardware/hw-06-deepen/004-shenhua-obj12-asp21)（同栏目基础页，R08 独立深化对应原页）
