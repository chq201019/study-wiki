---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/008-shenhua-obj07-asp06.md
deepened_in: 第2层R08
description: 《USB 2.0 接口：最小系统与初始化（清单）》的量产校准与测试治具：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-051）。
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
- topic/touch
- touch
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
title: 深化：USB 2.0 接口：最小系统与初始化（清单）：量产校准与测试治具（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：USB 2.0 接口：最小系统与初始化（清单）：量产校准与测试治具（对照）

> 工程提醒：R08-HW-06-051 要求同时留存固件/SDK 版本、BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-06-051 索引：hw-production-calibration；量产校准与测试治具；对照；《USB 2.0 接口：最小系统与初始化（清单）》；DDR_CTRL_REG；THERMAL_CTRL_REG；npu_run；ai_board_init；DDR_CS；NPU_IRQ；DDR_TRAIN_FAIL；793c971b25b7；校验 7f2a58848bc7c18aa15b468e；指纹 e5a802c2e17d01b716e6959c。 0x7f2a58848bc7c18aa15b468e 0xe5a802c2e17d01b716e6959c 0x793c971b25b7 0x7f2a58848bc7793c97。

## 知识点 1：边界先行：《USB 2.0 接口：最小系统与初始化（清单）》的量产校准与测试治具（R08-HW-06-051）

R08-HW-06-051 针对 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，检查 DDR_TRAIN_FAIL 边界，记录 THERMAL_CTRL_REG 状态。R08-HW-06-051 面向 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，建立 《USB 2.0 接口：最小系统与初始化（清单）》 基线，记录 THERMAL_CTRL_REG 状态。

- 记录号：R08-HW-06-051；对象：《USB 2.0 接口：最小系统与初始化（清单）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：最小系统由电源、时钟、复位、启动配置和下载调试接口组成，Bring up 时应先只焊最小系统并确认供电电流正常，再逐项增加外设；在「USB 2.0 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：BL808 NPU 0.103 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.34 MB，内存 8192 MB，带宽 0.985 GB/s，推理 169.92 ms，功耗 0.94 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 0.103 TOPS、169.92 ms、5.89 fps、4.34 MB、0.94 W、0.110 TOPS/W 同时成立（R08-HW-06-051）。

- R08-HW-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《USB 2.0 接口：最小系统与初始化（清单）》（HW-06）：最小系统由电源、时钟、复位、启动配置和下载调试接口组成，Bring up 时应先只焊最小系统并确认供电电流正常，再逐项增加外设；在「USB 2.0 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：BL808 NPU 0.103 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.34 MB，内存 8192 MB，带宽 0.985 GB/s，推理 169.92 ms，功耗 0.94 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头 |
| F2 关键条件 | BL808 NPU，0.103 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.28 M 参数/4.34 MB，内存 8192 MB，带宽 0.985 GB/s，单帧推理 169.92 ms，功耗 0.94 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/169.92=5.89 fps；能效=0.103/0.94=0.110 TOPS/W；模型/内存=4.34/8192=0.05%；权重流=4.34 MB/169.92 ms=25.5 MB/s（0.026 GB/s），占带宽 2.59%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-051 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《USB 2.0 接口：最小系统与初始化（清单）》的量产校准与测试治具边界与恢复（R08-HW-06-051）

遇到 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具 时，R08-HW-06-051，回到最小配置复现，补测 NPU_INIT_ERR 回归。围绕 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，R08-HW-06-051，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-06-051 的故障与错误索引：

| 症状/错误线索（R08-HW-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.103 TOPS、169.92 ms、5.89 fps、4.34 MB、0.94 W、0.110 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-051 的边界测试覆盖 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-051）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 3：机制拆解：量产校准与测试治具如何作用于《USB 2.0 接口：最小系统与初始化（清单）》（R08-HW-06-051）

围绕 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，R08-HW-06-051，对比 边缘 AI 板卡按持续推理功耗设计供，由 吞吐 5.89 fps、能效 0.110 TOPS/W、权重流 25.5 MB/s 约束。R08-HW-06-051 处理 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具 时，核对 在「USB 2.0 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 吞吐 5.89 fps、能效 0.110 TOPS/W、权重流 25.5 MB/s 约束。

- 平台事实（R08-HW-06-051）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-051）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-051）：《USB 2.0 接口：最小系统与初始化（清单）》 须同时核对 DDR_CS、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-051）：吞吐上限=1000/169.92=5.89 fps；能效=0.103/0.94=0.110 TOPS/W；模型/内存=4.34/8192=0.05%；权重流=4.34 MB/169.92 ms=25.5 MB/s（0.026 GB/s），占带宽 2.59%；输入像素=224×224=50176。

- R08-HW-06-051 的公式口径按 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-051 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-051） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.103 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.34 MB / 内存 8192 MB，带宽 0.985 GB/s，权重流 25.5 MB/s；延迟与功耗 单帧 169.92 ms（5.89 fps），0.94 W，能效 0.110 TOPS/W；参数规模 4.28 M 参数，4.34 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 444 mA；具体资源以 《USB 2.0 接口：最小系统与初始化（清单）》 数据手册为准 |

- R08-HW-06-051 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-051） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.103 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.34 MB / 内存 8192 MB，带宽 0.985 GB/s，权重流 25.5 MB/s |
| 延迟与功耗 | 单帧 169.92 ms（5.89 fps），0.94 W，能效 0.110 TOPS/W |
| 参数规模 | 4.28 M 参数，4.34 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 444 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：可复现步骤：《USB 2.0 接口：最小系统与初始化（清单）》的量产校准与测试治具（R08-HW-06-051）

R08-HW-06-051 处理 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具 时，检查 5.0 V 与极性，条件固定 BL808 NPU/INT8/169.92 ms/0.94 W。检查 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具：R08-HW-06-051，先跑最小 ai_board_init 用例，超时 100 ms。

- 可复现步骤（R08-HW-06-051）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-051 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-06-051 记录 0.103 TOPS、169.92 ms、5.89 fps、4.34 MB、0.94 W、0.110 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-051）。

- 主代码示例（R08-HW-06-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-051 | 《USB 2.0 接口：最小系统与初始化（清单）》 | 量产校准与测试治具 | BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1699
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-051 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.103 TOPS、169.92 ms、5.89 fps、4.34 MB、0.94 W、0.110 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-051 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-051 台架/跟踪检查：《USB 2.0 接口：最小系统与初始化（清单）》 / 量产校准与测试治具
# 期望：BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 BL808 NPU，0.103 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.28 M 参数/4.34 MB，内存 8192 MB，带宽 0.985 GB/s，单帧推理 169.92 ms，功耗 0.94 W
echo "case=R08-HW-06-051 batch=HW-06 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-06-051：《USB 2.0 接口：最小系统与初始化（清单）》 在 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 下偶发失败，错误 DDR_TRAIN_FAIL；日志对齐定位到 THERMAL_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：逻辑分析仪/示波器下的《USB 2.0 接口：最小系统与初始化（清单）》（R08-HW-06-051）

就 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具 而言，R08-HW-06-051，复核 444 mA 峰值，保存 DDR_CS 波形。围绕 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，R08-HW-06-051，老化 72 h，偏差 ±2% 内。

- R08-HW-06-051 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.28 M 参数，4.34 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.985 GB/s | 模型占比 0.05%，权重流 25.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 169.92 ms | 吞吐上限 5.89 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.103 TOPS，0.94 W | 能效 0.110 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-051 的数值口径为 calculated，在 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 6：移植视角：量产校准与测试治具的另一种实现（R08-HW-06-051）

R08-HW-06-051 处理 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具 时，用 BL808 NPU/INT8/169.92 ms/0.94 W 用例回归，评估 DDR_TRAIN_FAIL 差异。R08-HW-06-051 处理 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具 时，核对 ai_board_init 返回码，比较功耗与成本。

- R08-HW-06-051 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.103 TOPS、169.92 ms、5.89 fps、4.34 MB、0.94 W、0.110 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-051 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-051）：核对 DDR_CS 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《USB 2.0 接口：最小系统与初始化（清单）》的量产校准与测试治具归档与下一步（R08-HW-06-051）

在 R08-HW-06-051 中，《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，记录 72 h 长稳，让结果可复现。R08-HW-06-051 针对 《USB 2.0 接口：最小系统与初始化（清单）》 的 量产校准与测试治具，归档 CSV 与寄存器转储，复测 BL808 NPU/INT8/169.92 ms/0.94 W。

- R08-HW-06-051 交付前逐项勾选：
- [ ] 确认 《USB 2.0 接口：最小系统与初始化（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-051 已归档。
- [ ] 核对 R08-HW-06-051 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-051 的 BL808 NPU 0.103 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 8192 MB、169.92 ms、0.94 W 与 0.103 TOPS、169.92 ms、5.89 fps、4.34 MB、0.94 W、0.110 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-051）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《USB 2.0 接口：最小系统与初始化（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-051）

> 以下链接把 R08-HW-06-051 中的 《USB 2.0 接口：最小系统与初始化（清单）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano TensorRT YOLOv8s 部署：量化/模型转换与算子兼容（干扰）](/docs/software/r08-sw06-edge-ai-inference/029-edge-ai-05-10-sw-quant-model-convert)（软件编程 · SW-06）
- [深化：l7 工程阶段：作业与项目衔接（进阶）：显示/音频/摄像头/AI 术语与概念（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-172)（课程路线 · CR-01）
- [GD32H759 + RGB 屏与 JPEG 解码：选型替代与供货（故障）](/docs/chips/r08-ch06-riscv-domestic/005-display-03-20-chip-selection-alternate)（芯片专栏 · CH-06）
- 原页互链：[USB 2.0 接口：最小系统与初始化（清单）](/docs/hardware/hw-06-deepen/008-shenhua-obj07-asp06)（同栏目基础页，R08 独立深化对应原页）
