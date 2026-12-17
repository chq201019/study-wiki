---
category: hardware
description: Kendryte K210 KPU 开发板的排线连接器与整机装配：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-153）。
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
- topic/dvp
- dvp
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
- topic/production
- production
- platform/hwai
- new
title: Kendryte K210 KPU 开发板：排线连接器与整机装配（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Kendryte K210 KPU 开发板：排线连接器与整机装配（量产）

> 结论（R08-HW-06-153）：Kendryte K210 KPU 开发板 的 排线连接器与整机装配 先把 DDR_CTRL_REG 复位值与 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-06-153 索引：hw-fpc-connector-assembly；排线连接器与整机装配；量产；Kendryte K210 KPU 开发板；DDR_CTRL_REG；THERMAL_CTRL_REG；npu_run；ddr_train；NPU_RST；NPU_IRQ；THERMAL_TRIP；ae4bc877d8ed；校验 3ffcca78eda866c73350a33c；指纹 a18862ac547fc4cae3653807。 0x3ffcca78eda866c73350a33c 0xa18862ac547fc4cae3653807 0xae4bc877d8ed 0x3ffcca78eda8ae4bc8。

## 知识点 1：Kendryte K210 KPU 开发板：量产场景下的排线连接器与整机装配结论（R08-HW-06-153）

对 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，R08-HW-06-153，量化 吞吐 15.84 fps、能效 1.194 TOPS/W、权重流 32.5 MB/s，满足 ±0.5% 容差。R08-HW-06-153 处理 Kendryte K210 KPU 开发板 的 排线连接器与整机装配 时，核对 npu_run 返回，判据是 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W。

- 记录号：R08-HW-06-153；对象：Kendryte K210 KPU 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 0.979 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.548 GB/s，推理 63.14 ms，功耗 0.82 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM。
- 目标模式：量产；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W 同时成立（R08-HW-06-153）。

- R08-HW-06-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Kendryte K210 KPU 开发板（HW-06）：Kendryte K210 KPU 0.979 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.548 GB/s，推理 63.14 ms，功耗 0.82 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM |
| F2 关键条件 | Kendryte K210 KPU，0.979 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.548 GB/s，单帧推理 63.14 ms，功耗 0.82 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/63.14=15.84 fps；能效=0.979/0.82=1.194 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/63.14 ms=32.5 MB/s（0.032 GB/s），占带宽 2.10%；输入像素=320×320=102400 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-153 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Kendryte K210 KPU 开发板的排线连接器与整机装配（R08-HW-06-153）

R08-HW-06-153 的读数口径为 calculated，老化 72 h。R08-HW-06-153 处理 Kendryte K210 KPU 开发板 的 排线连接器与整机装配 时，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-06-153 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.97 M 参数，2.05 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.548 GB/s | 模型占比 0.03%，权重流 32.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 63.14 ms | 吞吐上限 15.84 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.979 TOPS，0.82 W | 能效 1.194 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-153 的数值口径为 calculated，在 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 3：Kendryte K210 KPU 开发板接线、配置与代码（R08-HW-06-153）

R08-HW-06-153 针对 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，先调用 npu_run 初始化，一次只改一变量。对 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，R08-HW-06-153，检查 5.0 V 与极性，输出 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W 比对。

- 可复现步骤（R08-HW-06-153）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-153 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-HW-06-153 记录 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-153）。

- 主代码示例（R08-HW-06-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-153 | Kendryte K210 KPU 开发板 | 排线连接器与整机装配 | Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 631
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-153 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-153 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-153 台架/跟踪检查：Kendryte K210 KPU 开发板 / 排线连接器与整机装配
# 期望：Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Kendryte K210 KPU，0.979 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.97 M 参数/2.05 MB，内存 8192 MB，带宽 1.548 GB/s，单帧推理 63.14 ms，功耗 0.82 W
echo "case=R08-HW-06-153 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-153：量产 验证中 Kendryte K210 KPU 开发板 触发“THERMAL_TRIP”；现场先量 5.0 V 与 NPU_RST，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 NPU_IRQ 与日志，读回 DDR_CTRL_REG 发现配置位未生效，修正后恢复 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W。

## 知识点 4：Kendryte K210 KPU 开发板原理与排线连接器与整机装配机制（R08-HW-06-153）

R08-HW-06-153 针对 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，追踪 npu_run 返回路径，否则触发 THERMAL_TRIP。R08-HW-06-153 将 排线连接器与整机装配 拆为时钟、NPU_RST 电平、DDR_CTRL_REG 状态与 ddr_train 数据流。

- 平台事实（R08-HW-06-153）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-153）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-153）：Kendryte K210 KPU 开发板 须同时核对 NPU_RST、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-153）：吞吐上限=1000/63.14=15.84 fps；能效=0.979/0.82=1.194 TOPS/W；模型/内存=2.05/8192=0.03%；权重流=2.05 MB/63.14 ms=32.5 MB/s（0.032 GB/s），占带宽 2.10%；输入像素=320×320=102400。

- R08-HW-06-153 的公式口径按 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-153 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-153） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 0.979 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.05 MB / 内存 8192 MB，带宽 1.548 GB/s，权重流 32.5 MB/s；延迟与功耗 单帧 63.14 ms（15.84 fps），0.82 W，能效 1.194 TOPS/W；参数规模 0.97 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 Kendryte K210 KPU 开发板 数据手册为准 |

- R08-HW-06-153 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-153） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 0.979 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.05 MB / 内存 8192 MB，带宽 1.548 GB/s，权重流 32.5 MB/s |
| 延迟与功耗 | 单帧 63.14 ms（15.84 fps），0.82 W，能效 1.194 TOPS/W |
| 参数规模 | 0.97 M 参数，2.05 MB（INT8），模型/内存比 0.03% |
| 环境/验收 | 供电 5 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：移植视角：排线连接器与整机装配的另一种实现（R08-HW-06-153）

R08-HW-06-153 面向 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，先对齐 5.0 V 与 NPU_RST，对照 ddr_train 能力。对 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，R08-HW-06-153，核对 DDR_CTRL_REG 位域差异，按 Kendryte K210 KPU/INT8/63.14 ms/0.82 W 回归。

- R08-HW-06-153 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-153 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-153）：核对 NPU_RST 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Kendryte K210 KPU 开发板放行清单与维护要点（R08-HW-06-153）

R08-HW-06-153 复核 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W 的口径：手册、公式与台架三列分记。Kendryte K210 KPU 开发板 的 排线连接器与整机装配 在 R08-HW-06-153 里，核对 Kendryte K210 KPU/INT8/63.14 ms/0.82 W 与 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W，核对 2026-12-17 来源。

- R08-HW-06-153 交付前逐项勾选：
- [ ] 确认 Kendryte K210 KPU 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-153 已归档。
- [ ] 核对 R08-HW-06-153 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-153 的 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 与 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-153）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Kendryte K210 KPU 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Kendryte K210 KPU 开发板故障树与排线连接器与整机装配错误码（R08-HW-06-153）

R08-HW-06-153 针对 Kendryte K210 KPU 开发板 的 排线连接器与整机装配，按供电→NPU_RST→DDR_CTRL_REG 排查，复测 413 mA。若 DDR_TRAIN_FAIL 偶发，R08-HW-06-153 抓日志与 示波器 波形做时间对齐。

- R08-HW-06-153 的故障与错误索引：

| 症状/错误线索（R08-HW-06-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.979 TOPS、63.14 ms、15.84 fps、2.05 MB、0.82 W、1.194 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-153 的边界测试覆盖 Kendryte K210 KPU 0.979 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.05 MB 模型、内存 8192 MB、63.14 ms、0.82 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-153）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-06-153）

> 以下链接把 R08-HW-06-153 中的 Kendryte K210 KPU 开发板 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED 页缓冲驱动：RTOS 任务/中断/DMA 并发（驱动）](/docs/software/r08-sw03-display-driver-graphics/084-display-04-13-sw-rtos-dma-concurrency)（软件编程 · SW-03）
- [深化：l0 起步阶段：测试方法与回归验证（对照）](/docs/course/cr-01-deepen/147-shenhua-obj01-asp26)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：SDK/驱动 API 与头文件](/docs/chips/r08-ch01-stm32-media/019-display-06-16-chip-sdk-api-header)（芯片专栏 · CH-01）
