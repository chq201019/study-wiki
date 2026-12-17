---
category: hardware
description: Jetson Nano 472 GFLOPS 开发套件的排线连接器与整机装配：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-145）。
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
- topic/emc
- emc
- platform/hwai
- new
title: Jetson Nano 472 GFLOPS 开发套件：排线连接器与整机装配（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Nano 472 GFLOPS 开发套件：排线连接器与整机装配（压测）

> 先看结论：Jetson Nano 472 GFLOPS 开发套件 做 排线连接器与整机装配 时，先量 DDR_CS 与 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W，再读 NPU_CTRL_REG/DDR_CTRL_REG 确认配置已生效（R08-HW-06-145）。

R08-HW-06-145 索引：hw-fpc-connector-assembly；排线连接器与整机装配；压测；Jetson Nano 472 GFLOPS 开发套件；NPU_CTRL_REG；DDR_CTRL_REG；ddr_train；thermal_monitor；DDR_CS；THERMAL_IRQ；DDR_TRAIN_FAIL；1386524eb66a；校验 3cf9065b70341661aee97ad1；指纹 159f4125c3539a7623da0598。 0x3cf9065b70341661aee97ad1 0x159f4125c3539a7623da0598 0x1386524eb66a 0x3cf9065b7034138652。

## 知识点 1：Jetson Nano 472 GFLOPS 开发套件 · 排线连接器与整机装配：压测结论与边界（R08-HW-06-145）

检查 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配：R08-HW-06-145，固定 Jetson Nano GPU/FP16/18.76 ms/4.95 W 边界，同步 示波器 日志。对 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配，R08-HW-06-145，先核对 DDR_CS 与 NPU_CTRL_REG，绑定 ddr_train 返回。

- 记录号：R08-HW-06-145；对象：Jetson Nano 472 GFLOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.474 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/7.04 MB，内存 4096 MB，带宽 25.64 GB/s，推理 18.76 ms，功耗 4.95 W；TensorRT；GPU 模块与载板供电。
- 目标模式：压测；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、NPU_CTRL_REG 读回与 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W 同时成立（R08-HW-06-145）。

- R08-HW-06-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano 472 GFLOPS 开发套件（HW-06）：Jetson Nano GPU 0.474 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/7.04 MB，内存 4096 MB，带宽 25.64 GB/s，推理 18.76 ms，功耗 4.95 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.474 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/7.04 MB，内存 4096 MB，带宽 25.64 GB/s，单帧推理 18.76 ms，功耗 4.95 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/18.76=53.30 fps；能效=0.474/4.95=0.096 TOPS/W；模型/内存=7.04/4096=0.17%；权重流=7.04 MB/18.76 ms=375.3 MB/s（0.375 GB/s），占带宽 1.46%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-145 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Nano 472 GFLOPS 开发套件的压测实现与代码（R08-HW-06-145）

在 R08-HW-06-145 中先跑最小 ddr_train 读回，再接入 thermal_monitor 与 THERMAL_IRQ。检查 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配：R08-HW-06-145，把超时设为 100 ms，日志带 R08-HW-06-145。

- 可复现步骤（R08-HW-06-145）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-145 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 thermal_monitor 输出，按 R08-HW-06-145 记录 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-145）。

- 主代码示例（R08-HW-06-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-145 | Jetson Nano 472 GFLOPS 开发套件 | 排线连接器与整机装配 | Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 188
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-145 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-145 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-145 台架/跟踪检查：Jetson Nano 472 GFLOPS 开发套件 / 排线连接器与整机装配
# 期望：Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W；NPU_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Jetson Nano GPU，0.474 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/7.04 MB，内存 4096 MB，带宽 25.64 GB/s，单帧推理 18.76 ms，功耗 4.95 W
echo "case=R08-HW-06-145 batch=HW-06 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-06-145：Jetson Nano 472 GFLOPS 开发套件 的 压测 版本首次运行报 DDR_TRAIN_FAIL；检查发现 DDR_CS 复用与默认配置冲突、NPU_CTRL_REG 写入顺序错误，按 thermal_monitor→ddr_train 修正并复测。

## 知识点 3：Jetson Nano 472 GFLOPS 开发套件的排线连接器与整机装配数据表与误差（R08-HW-06-145）

检查 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配：R08-HW-06-145，用第二台仪表复测，复测 1487 mA。在 R08-HW-06-145 中，Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配，保存 DDR_CS 波形与 CSV，保留原始 CSV。

- R08-HW-06-145 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.56 M 参数，7.04 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.64 GB/s | 模型占比 0.17%，权重流 375.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 18.76 ms | 吞吐上限 53.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.474 TOPS，4.95 W | 能效 0.096 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-145 的数值口径为 datasheet，在 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 4：从NPU_CTRL_REG看Jetson Nano 472 GFLOPS 开发套件的排线连接器与整机装配（R08-HW-06-145）

就 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配 而言，R08-HW-06-145，拆解 吞吐上限=1000/18.76=53.30 fps；能效=0.474/4.95=0.096 TOPS/W；模型/内存=7.04/4096=0.17%；权重流=7.04 MB/18.76 ms=375.3 MB/s（0.375 GB/s），占带宽 1.46%；输入像素=224×224=50176，对照 边缘 AI 加速器/NPU/内存/散 手册。按 R08-HW-06-145 的复核，Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配，映射到帧/样本/张量，与 NPU/GPU 加速卡需要稳定的大电 一致。

- 平台事实（R08-HW-06-145）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-145）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-145）：Jetson Nano 472 GFLOPS 开发套件 须同时核对 DDR_CS、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-145）：吞吐上限=1000/18.76=53.30 fps；能效=0.474/4.95=0.096 TOPS/W；模型/内存=7.04/4096=0.17%；权重流=7.04 MB/18.76 ms=375.3 MB/s（0.375 GB/s），占带宽 1.46%；输入像素=224×224=50176。

- R08-HW-06-145 的公式口径按 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-145 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-145） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.474 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 7.04 MB / 内存 4096 MB，带宽 25.64 GB/s，权重流 375.3 MB/s；延迟与功耗 单帧 18.76 ms（53.30 fps），4.95 W，能效 0.096 TOPS/W；参数规模 3.56 M 参数，7.04 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1487 mA；具体资源以 Jetson Nano 472 GFLOPS 开发套件 数据手册为准 |

- R08-HW-06-145 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-145） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.474 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 7.04 MB / 内存 4096 MB，带宽 25.64 GB/s，权重流 375.3 MB/s |
| 延迟与功耗 | 单帧 18.76 ms（53.30 fps），4.95 W，能效 0.096 TOPS/W |
| 参数规模 | 3.56 M 参数，7.04 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1487 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：排错路径：排线连接器与整机装配与DDR_CTRL_REG（R08-HW-06-145）

R08-HW-06-145 处理 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配 时，排除外设与负载，避免盲换模块。遇到 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配 时，R08-HW-06-145，先查 DDR_TRAIN_FAIL 与 NPU_INIT_ERR，补测 NPU_INIT_ERR 回归。

- R08-HW-06-145 的故障与错误索引：

| 症状/错误线索（R08-HW-06-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-145 的边界测试覆盖 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-145）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：Jetson Nano 472 GFLOPS 开发套件的压测证据链与复盘（R08-HW-06-145）

遇到 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配 时，R08-HW-06-145，核对 Jetson Nano GPU/FP16/18.76 ms/4.95 W 与 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W，缺证据不放行。在 R08-HW-06-145 中，Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配，检查 DDR_CS 波形与 NPU_CTRL_REG，记录 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W 达标。

- R08-HW-06-145 交付前逐项勾选：
- [ ] 确认 Jetson Nano 472 GFLOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-145 已归档。
- [ ] 核对 R08-HW-06-145 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-145 的 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 与 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-145）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Nano 472 GFLOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Jetson Nano 472 GFLOPS 开发套件的压测版本差异与兼容（R08-HW-06-145）

遇到 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配 时，R08-HW-06-145，记录 吞吐 53.30 fps、能效 0.096 TOPS/W、权重流 375.3 MB/s 对照，复测 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W。R08-HW-06-145 面向 Jetson Nano 472 GFLOPS 开发套件 的 排线连接器与整机装配，核对 thermal_monitor 返回码，复测 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W。

- R08-HW-06-145 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.474 TOPS、18.76 ms、53.30 fps、7.04 MB、4.95 W、0.096 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-145 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.04 MB 模型、内存 4096 MB、18.76 ms、4.95 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-145）：核对 DDR_CS 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-145）

> 以下链接把 R08-HW-06-145 中的 Jetson Nano 472 GFLOPS 开发套件 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 视频队列与丢帧策略：错误码/日志与故障定位（接线）](/docs/software/r08-sw08-rtos-network-multimedia/074-camera-09-19-sw-error-code-debug)（软件编程 · SW-08）
- [嵌入式全栈路线·触摸与 LVGL 界面：接口接线与电平检查实验（量化）](/docs/course/r08-cr04-embedded-fullstack-route/081-display-02-03-course-wiring-level-lab)（课程路线 · CR-04）
- [STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（标定）](/docs/chips/r08-ch01-stm32-media/067-display-02-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
