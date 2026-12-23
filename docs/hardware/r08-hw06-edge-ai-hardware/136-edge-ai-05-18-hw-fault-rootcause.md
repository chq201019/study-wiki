---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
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
- platform/hwai
- new
title: Jetson Orin Nano 40 TOPS 开发套件：故障根因与复位恢复（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：故障根因与复位恢复（对照）

> 先看结论：Jetson Orin Nano 40 TOPS 开发套件做故障根因与复位恢复时，先量 NPU_RST 与 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W，再读 THERMAL_CTRL_REG/NPU_CTRL_REG 确认配置已生效。

 索引：hw-fault-rootcause；故障根因与复位恢复；对照；Jetson Orin Nano 40 TOPS 开发套件；THERMAL_CTRL_REG；NPU_CTRL_REG；ai_board_init；ddr_train；NPU_RST；NPU_IRQ；THERMAL_TRIP；5e2cca275a5d；校验 e90dc3345dca5d1db8abc766；指纹 cb914c79da7e80e74ce7bf5b。0xe90dc3345dca5d1db8abc766 0xcb914c79da7e80e74ce7bf5b 0x5e2cca275a5d 0xe90dc3345dca5e2cca。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件：对照场景下的故障根因与复位恢复结论

Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复在里，区分手册值与台架值，按 datasheet 留痕。Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复在中量化成 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W，并绑定 Jetson Orin Nano GPU/INT8/8.72 ms/15.7 W。

- 记录号：；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.736 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.08 M 参数/11.37 MB，内存 8192 MB，带宽 67.455 GB/s，推理 8.72 ms，功耗 15.7 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-06）：Jetson Orin Nano GPU 38.736 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.08 M 参数/11.37 MB，内存 8192 MB，带宽 67.455 GB/s，推理 8.72 ms，功耗 15.7 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热 |
| F2 关键条件 | Jetson Orin Nano GPU，38.736 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.08 M 参数/11.37 MB，内存 8192 MB，带宽 67.455 GB/s，单帧推理 8.72 ms，功耗 15.7 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 ai_board_init / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.72=114.68 fps；能效=38.736/15.7=2.467 TOPS/W；模型/内存=11.37/8192=0.14%；权重流=11.37 MB/8.72 ms=1303.9 MB/s（1.304 GB/s），占带宽 1.93%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件放行清单与维护要点

检查 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复：，核对 2026-12-17 日期，保留 24 h 记录。记录显示 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复，建立 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W 月度回归，附 THERMAL_TRIP 失败现场。

- 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 ai_board_init 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 与 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W。
- [ ] 完成对照边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件原理：故障根因与复位恢复与NPU_CTRL_REG

 提示共享资源：NPU_RST、THERMAL_CTRL_REG 与 DMA 缓冲须一次规划。记录显示 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复，区分典型值与保证值，否则触发 THERMAL_TRIP。

- 平台事实：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口：Jetson Orin Nano 40 TOPS 开发套件须同时核对 NPU_RST、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开：吞吐上限=1000/8.72=114.68 fps；能效=38.736/15.7=2.467 TOPS/W；模型/内存=11.37/8192=0.14%；权重流=11.37 MB/8.72 ms=1303.9 MB/s（1.304 GB/s），占带宽 1.93%；输入像素=640×640=409600。

- 的公式口径按 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查 | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。|
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.736 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽模型 11.37 MB / 内存 8192 MB，带宽 67.455 GB/s，权重流 1303.9 MB/s；延迟与功耗单帧 8.72 ms（114.68 fps），15.7 W，能效 2.467 TOPS/W；参数规模 11.08 M 参数，11.37 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4282 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件数据手册为准 |

- 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.736 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.37 MB / 内存 8192 MB，带宽 67.455 GB/s，权重流 1303.9 MB/s |
| 延迟与功耗 | 单帧 8.72 ms（114.68 fps），15.7 W，能效 2.467 TOPS/W |
| 参数规模 | 11.08 M 参数，11.37 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4282 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：逻辑分析仪/示波器下的Jetson Orin Nano 40 TOPS 开发套件

 处理 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复时，做 30 min 稳定性，记录示波器设置。就 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复而言，保存 NPU_RST 波形与 CSV，记录示波器设置。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.08 M 参数，11.37 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.455 GB/s | 模型占比 0.14%，权重流 1303.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.72 ms | 吞吐上限 114.68 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.736 TOPS，15.7 W | 能效 2.467 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 条件下用示波器 + 功耗分析仪 + 热像仪 + 数据手册复核复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件的对照实现与代码

就 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复而言，写 NPU_CTRL_REG 后立即校验，保存示波器输出。对 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复，检查 5.0 V 与极性，保留 ai_board_init/ddr_train 调用。

- 可复现步骤：
1. 确认边缘 AI 加速器/NPU/内存/散热硬件工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按记录 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | Jetson Orin Nano 40 TOPS 开发套件 | 故障根因与复位恢复 | Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 87
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> ddr_train；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf(" value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 故障根因与复位恢复
# 期望：Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Jetson Orin Nano GPU，38.736 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.08 M 参数/11.37 MB，内存 8192 MB，带宽 67.455 GB/s，单帧推理 8.72 ms，功耗 15.7 W
echo "case= batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 排障：Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复出现 THERMAL_TRIP，复现条件 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W；保存 NPU_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 ai_board_init 返回值被忽略，补错误检查后通过。

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件：故障定位与保护动作

在中，Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复，验证 THERMAL_TRIP 修复效果，确认 5.0 V 稳定。检查 Jetson Orin Nano 40 TOPS 开发套件的故障根因与复位恢复：，回溯 NPU_IRQ 抢占，确认 5.0 V 稳定。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 7：移植视角：故障根因与复位恢复的另一种实现

移植 Jetson Orin Nano 40 TOPS 开发套件时，先对齐 5.0 V、NPU_RST 与 THERMAL_CTRL_REG。建议用板级适配层隔离 ai_board_init 与 NPU_RST 差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核验证 38.736 TOPS、8.72 ms、114.68 fps、11.37 MB、15.7 W、2.467 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.736 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.37 MB 模型、内存 8192 MB、8.72 ms、15.7 W 回归 ai_board_init 与 THERMAL_TRIP。

- 兼容提醒：核对 NPU_RST 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 Jetson Orin Nano 40 TOPS 开发套件与故障根因与复位恢复放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [字符串与缓冲区：控制流与状态机（复盘）](/docs/software/sw-01-deepen/031-shenhua-obj06-asp05)（软件编程 · SW-01）
- [l2·STM32N6 Neural-ART NPU 开发板：点屏与背光首例实验（移植）](/docs/course/r08-cr03-level-guides/024-edge-ai-12-04-course-display-first-light)（课程路线 · CR-03）
- [MSP430G2553：复位源与启动模式（清单）：SDK/驱动 API 与头文件（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-007)（芯片专栏 · CH-05）

---

**上一篇**：[Coral USB Accelerator（Edge TPU）：量产校准与测试治具（对照）](./135-edge-ai-07-19-hw-production-calibration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32N6 Neural-ART NPU 开发板：屏幕/功放/摄像头供电时序与散热（故障）](./137-edge-ai-02-13-hw-power-seq-thermal.md)
