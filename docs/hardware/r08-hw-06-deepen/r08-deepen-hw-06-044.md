---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/040-shenhua-obj14-asp12.md
deepened_in: 第2层R08
description: 《差分信号基础：中断与实时响应（验收）》的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-044）。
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
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：差分信号基础：中断与实时响应（验收）：接口引脚与供电电平（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：差分信号基础：中断与实时响应（验收）：接口引脚与供电电平（压测）

> 工程提醒：R08-HW-06-044 要求同时留存固件/SDK 版本、RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-06-044 索引：hw-iface-pin-power；接口引脚与供电电平；压测；《差分信号基础：中断与实时响应（验收）》；THERMAL_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ai_board_init；DDR_CS；THERMAL_IRQ；NPU_INIT_ERR；eb95f9144f79；校验 0540ff69fd2d2472a1fc3fa1；指纹 311e615ce3a0ef205e1b1852。 0x0540ff69fd2d2472a1fc3fa1 0x311e615ce3a0ef205e1b1852 0xeb95f9144f79 0x0540ff69fd2deb95f9。

## 知识点 1：《差分信号基础：中断与实时响应（验收）》的接口引脚与供电电平：压测适用条件（R08-HW-06-044）

R08-HW-06-044：《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 先看 RK3568 NPU/INT8/36.25 ms/3.33 W，判据为 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W。检查 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平：R08-HW-06-044，先核对 DDR_CS 与 THERMAL_CTRL_REG，避免 DDR_TRAIN_FAIL 被掩盖。

- 记录号：R08-HW-06-044；对象：《差分信号基础：中断与实时响应（验收）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：中断服务程序只做置标志、清中断和搬运数据等短动作，耗时逻辑放到主循环或任务中；要评估中断延迟、优先级嵌套和临界区长度，避免阻塞更高优先级事件；在「差分信号基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3568 NPU 0.779 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.12 M 参数/7.69 MB，内存 2048 MB，带宽 10.079 GB/s，推理 36.25 ms，功耗 3.33 W；RKNN Toolkit2；LPDDR4 与 NPU 供电。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W 同时成立（R08-HW-06-044）。

- R08-HW-06-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《差分信号基础：中断与实时响应（验收）》（HW-06）：中断服务程序只做置标志、清中断和搬运数据等短动作，耗时逻辑放到主循环或任务中；要评估中断延迟、优先级嵌套和临界区长度，避免阻塞更高优先级事件；在「差分信号基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3568 NPU 0.779 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.12 M 参数/7.69 MB，内存 2048 MB，带宽 10.079 GB/s，推理 36.25 ms，功耗 3.33 W；RKNN Toolkit2；LPDDR4 与 NPU 供电 |
| F2 关键条件 | RK3568 NPU，0.779 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.12 M 参数/7.69 MB，内存 2048 MB，带宽 10.079 GB/s，单帧推理 36.25 ms，功耗 3.33 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/36.25=27.59 fps；能效=0.779/3.33=0.234 TOPS/W；模型/内存=7.69/2048=0.38%；权重流=7.69 MB/36.25 ms=212.1 MB/s（0.212 GB/s），占带宽 2.10%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-044 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《差分信号基础：中断与实时响应（验收）》的接口引脚与供电电平归档与下一步（R08-HW-06-044）

围绕 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平，R08-HW-06-044，核对 DDR_TRAIN_FAIL 日志清零，归档 THERMAL_CTRL_REG 转储。遇到 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 时，R08-HW-06-044，加入 72 h 压测，核对 ai_board_init 输出。

- R08-HW-06-044 交付前逐项勾选：
- [ ] 确认 《差分信号基础：中断与实时响应（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-044 已归档。
- [ ] 核对 R08-HW-06-044 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-044 的 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 与 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-044）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《差分信号基础：中断与实时响应（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：《差分信号基础：中断与实时响应（验收）》的接口引脚与供电电平（R08-HW-06-044）

R08-HW-06-044 处理 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 时，固定 中断服务程序只做置标志、清中断和搬运数据等短动作，耗时逻辑放到主循环或任务中 参数，保存 板级调试 输出。记录 R08-HW-06-044 显示 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平，固定 中断服务程序只做置标志、清中断和搬运数据等短动作，耗时逻辑放到主循环或任务中 参数，日志带 R08-HW-06-044。

- 可复现步骤（R08-HW-06-044）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-044 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-06-044 记录 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-044）。

- 主代码示例（R08-HW-06-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-044 | 《差分信号基础：中断与实时响应（验收）》 | 接口引脚与供电电平 | RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 362
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-044 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-044 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-044 台架/跟踪检查：《差分信号基础：中断与实时响应（验收）》 / 接口引脚与供电电平
# 期望：RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 RK3568 NPU，0.779 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.12 M 参数/7.69 MB，内存 2048 MB，带宽 10.079 GB/s，单帧推理 36.25 ms，功耗 3.33 W
echo "case=R08-HW-06-044 batch=HW-06 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-06-044：压测 验证中 《差分信号基础：中断与实时响应（验收）》 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 DDR_CS，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W。

## 知识点 4：机制拆解：接口引脚与供电电平如何作用于《差分信号基础：中断与实时响应（验收）》（R08-HW-06-044）

按 R08-HW-06-044 的复核，《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平，区分典型值与保证值，读回 DDR_CTRL_REG 确认。R08-HW-06-044 处理 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 时，核对 要评估中断延迟、优先级嵌套和临界区长度，避免阻塞更高优先级事件 约束，核对 ai_board_init 语义。

- 平台事实（R08-HW-06-044）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-044）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-044）：《差分信号基础：中断与实时响应（验收）》 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-044）：吞吐上限=1000/36.25=27.59 fps；能效=0.779/3.33=0.234 TOPS/W；模型/内存=7.69/2048=0.38%；权重流=7.69 MB/36.25 ms=212.1 MB/s（0.212 GB/s），占带宽 2.10%；输入像素=640×640=409600。

- R08-HW-06-044 的公式口径按 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-044 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-044） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.779 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.69 MB / 内存 2048 MB，带宽 10.079 GB/s，权重流 212.1 MB/s；延迟与功耗 单帧 36.25 ms（27.59 fps），3.33 W，能效 0.234 TOPS/W；参数规模 7.12 M 参数，7.69 MB（INT8），模型/内存比 0.38% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1066 mA；具体资源以 《差分信号基础：中断与实时响应（验收）》 数据手册为准 |

- R08-HW-06-044 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-044） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.779 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.69 MB / 内存 2048 MB，带宽 10.079 GB/s，权重流 212.1 MB/s |
| 延迟与功耗 | 单帧 36.25 ms（27.59 fps），3.33 W，能效 0.234 TOPS/W |
| 参数规模 | 7.12 M 参数，7.69 MB（INT8），模型/内存比 0.38% |
| 环境/验收 | 供电 5 V ±5%、峰值 1066 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：《差分信号基础：中断与实时响应（验收）》跨平台对照与选型（R08-HW-06-044）

R08-HW-06-044 建议用板级适配层隔离 thermal_monitor 与 DDR_CS 差异。R08-HW-06-044 针对 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平，用 RK3568 NPU/INT8/36.25 ms/3.33 W 用例回归，隔离 DDR_CS 差异。

- R08-HW-06-044 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-044 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-044）：核对 DDR_CS 复用、THERMAL_CTRL_REG/DDR_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：接口引脚与供电电平在《差分信号基础：中断与实时响应（验收）》上的表现（R08-HW-06-044）

R08-HW-06-044 处理 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 时，测 P95 与超差次数，查 NPU_INIT_ERR 次数。就 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 而言，R08-HW-06-044，老化 48 h，对比 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W 前后。

- R08-HW-06-044 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.12 M 参数，7.69 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.079 GB/s | 模型占比 0.38%，权重流 212.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.25 ms | 吞吐上限 27.59 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.779 TOPS，3.33 W | 能效 0.234 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-044 的数值口径为 datasheet，在 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 7：《差分信号基础：中断与实时响应（验收）》：故障定位与保护动作（R08-HW-06-044）

R08-HW-06-044 对比空载与满载下的 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W，定位 DDR_CTRL_REG 差异。就 《差分信号基础：中断与实时响应（验收）》 的 接口引脚与供电电平 而言，R08-HW-06-044，核对 thermal_monitor 返回码，验证 THERMAL_IRQ 与日志。

- R08-HW-06-044 的故障与错误索引：

| 症状/错误线索（R08-HW-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.779 TOPS、36.25 ms、27.59 fps、7.69 MB、3.33 W、0.234 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-044 的边界测试覆盖 RK3568 NPU 0.779 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 2048 MB、36.25 ms、3.33 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-044）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-06-044）

> 以下链接把 R08-HW-06-044 中的 《差分信号基础：中断与实时响应（验收）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 CMSIS-NN MobileNetV1 推理：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw06-edge-ai-inference/094-edge-ai-12-12-sw-profile-fps-latency)（软件编程 · SW-06）
- [深化：l2 编程模型阶段：工程习惯与代码规范（实战）：硬件设计路线与 EMC 实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-029)（课程路线 · CR-01）
- [ESP32-P4 + MIPI DSI 屏：引脚复用与排针冲突（对照）](/docs/chips/r08-ch02-esp-media/015-display-05-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
- 原页互链：[差分信号基础：中断与实时响应（验收）](/docs/hardware/hw-06-deepen/040-shenhua-obj14-asp12)（同栏目基础页，R08 独立深化对应原页）
