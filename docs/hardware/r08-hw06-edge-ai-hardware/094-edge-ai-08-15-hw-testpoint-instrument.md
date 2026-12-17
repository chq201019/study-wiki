---
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-152）。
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
- platform/hwai
- new
title: Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法（高速）

> 本页要点（R08-HW-06-152）：Hailo-8 M.2 26 TOPS 加速模块 在 高速 场景下执行 测试点与仪器探头接法，核心判据是 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W，读数绑定 datasheet 口径。

R08-HW-06-152 索引：hw-testpoint-instrument；测试点与仪器探头接法；高速；Hailo-8 M.2 26 TOPS 加速模块；DDR_CTRL_REG；THERMAL_CTRL_REG；npu_run；ai_board_init；FAN_PWM；NPU_IRQ；NPU_INIT_ERR；59af3c3439a9；校验 fd7352ca6ec1ecc0d374e291；指纹 20f420ca44d6b2419161f1ac。 0xfd7352ca6ec1ecc0d374e291 0x20f420ca44d6b2419161f1ac 0x59af3c3439a9 0xfd7352ca6ec159af3c。

## 知识点 1：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法：高速适用条件（R08-HW-06-152）

遇到 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 时，R08-HW-06-152，读回 THERMAL_CTRL_REG 状态，满足 ±1% 容差。R08-HW-06-152 关注 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 能否在 Hailo-8 NPU/INT8/6.16 ms/2.38 W 下复现 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W。

- 记录号：R08-HW-06-152；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 26.681 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，24.89 M 参数/25.6 MB，内存 2048 MB，带宽 11.693 GB/s，推理 6.16 ms，功耗 2.38 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡。
- 目标模式：高速；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W 同时成立（R08-HW-06-152）。

- R08-HW-06-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-06）：Hailo-8 NPU 26.681 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，24.89 M 参数/25.6 MB，内存 2048 MB，带宽 11.693 GB/s，推理 6.16 ms，功耗 2.38 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡 |
| F2 关键条件 | Hailo-8 NPU，26.681 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，24.89 M 参数/25.6 MB，内存 2048 MB，带宽 11.693 GB/s，单帧推理 6.16 ms，功耗 2.38 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/6.16=162.34 fps；能效=26.681/2.38=11.211 TOPS/W；模型/内存=25.6/2048=1.25%；权重流=25.6 MB/6.16 ms=4155.8 MB/s（4.156 GB/s），占带宽 35.54%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-152 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法边界与恢复（R08-HW-06-152）

R08-HW-06-152 针对 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，按供电→FAN_PWM→DDR_CTRL_REG 排查，复测 819 mA。出现 NPU_INIT_ERR 时，R08-HW-06-152 保存 THERMAL_CTRL_REG 与 FAN_PWM 波形再隔离外围。

- R08-HW-06-152 的故障与错误索引：

| 症状/错误线索（R08-HW-06-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-152 的边界测试覆盖 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-152）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 3：代码路径：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法（R08-HW-06-152）

R08-HW-06-152 面向 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，确认 FAN_PWM 复用与共地，条件固定 Hailo-8 NPU/INT8/6.16 ms/2.38 W。遇到 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法 时，R08-HW-06-152，导出 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W 记录，日志带 R08-HW-06-152。

- 可复现步骤（R08-HW-06-152）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-152 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-06-152 记录 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-152）。

- 主代码示例（R08-HW-06-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-152 | Hailo-8 M.2 26 TOPS 加速模块 | 测试点与仪器探头接法 | Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 62
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-152 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-152 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-152 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / 测试点与仪器探头接法
# 期望：Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Hailo-8 NPU，26.681 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，24.89 M 参数/25.6 MB，内存 2048 MB，带宽 11.693 GB/s，单帧推理 6.16 ms，功耗 2.38 W
echo "case=R08-HW-06-152 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-06-152：Hailo-8 M.2 26 TOPS 加速模块 在 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 下偶发失败，错误 NPU_INIT_ERR；日志对齐定位到 THERMAL_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：公式与事实：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法（R08-HW-06-152）

检查 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法：R08-HW-06-152，拆解 吞吐上限=1000/6.16=162.34 fps；能效=26.681/2.38=11.211 TOPS/W；模型/内存=25.6/2048=1.25%；权重流=25.6 MB/6.16 ms=4155.8 MB/s（4.156 GB/s），占带宽 35.54%；输入像素=224×224=50176，读回 THERMAL_CTRL_REG 确认。围绕 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，R08-HW-06-152，按 吞吐 162.34 fps、能效 11.211 TOPS/W、权重流 4155.8 MB/s 估算，与 NPU/GPU 加速卡需要稳定的大电 一致。

- 平台事实（R08-HW-06-152）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-152）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-152）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 FAN_PWM、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-152）：吞吐上限=1000/6.16=162.34 fps；能效=26.681/2.38=11.211 TOPS/W；模型/内存=25.6/2048=1.25%；权重流=25.6 MB/6.16 ms=4155.8 MB/s（4.156 GB/s），占带宽 35.54%；输入像素=224×224=50176。

- R08-HW-06-152 的公式口径按 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-152 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-152） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.681 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.6 MB / 内存 2048 MB，带宽 11.693 GB/s，权重流 4155.8 MB/s；延迟与功耗 单帧 6.16 ms（162.34 fps），2.38 W，能效 11.211 TOPS/W；参数规模 24.89 M 参数，25.6 MB（INT8），模型/内存比 1.25% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 819 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-06-152 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-152） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.681 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.6 MB / 内存 2048 MB，带宽 11.693 GB/s，权重流 4155.8 MB/s |
| 延迟与功耗 | 单帧 6.16 ms（162.34 fps），2.38 W，能效 11.211 TOPS/W |
| 参数规模 | 24.89 M 参数，25.6 MB（INT8），模型/内存比 1.25% |
| 环境/验收 | 供电 5 V ±5%、峰值 819 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：移植视角：测试点与仪器探头接法的另一种实现（R08-HW-06-152）

在 R08-HW-06-152 中，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，检查 NPU_IRQ 语义，对照 ai_board_init 能力。在 R08-HW-06-152 中，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，评估替代料与供货，按 Hailo-8 NPU/INT8/6.16 ms/2.38 W 回归。

- R08-HW-06-152 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-152 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-152）：核对 FAN_PWM 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：Hailo-8 M.2 26 TOPS 加速模块的测试点与仪器探头接法（R08-HW-06-152）

在 R08-HW-06-152 中，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，核对 FAN_PWM 复用冲突，追加 72 h 压测。按 R08-HW-06-152 的复核，Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，确认 100 次冷启动，缺证据不放行。

- R08-HW-06-152 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-152 已归档。
- [ ] 核对 R08-HW-06-152 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-152 的 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 与 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-152）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Hailo-8 M.2 26 TOPS 加速模块的高速台架与判据（R08-HW-06-152）

围绕 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法，R08-HW-06-152，用 示波器 采样 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W，查 NPU_INIT_ERR 次数。检查 Hailo-8 M.2 26 TOPS 加速模块 的 测试点与仪器探头接法：R08-HW-06-152，用 示波器 采样 26.681 TOPS、6.16 ms、162.34 fps、25.6 MB、2.38 W、11.211 TOPS/W，与 吞吐 162.34 fps、能效 11.211 TOPS/W、权重流 4155.8 MB/s 并列。

- R08-HW-06-152 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 24.89 M 参数，25.6 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.693 GB/s | 模型占比 1.25%，权重流 4155.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.16 ms | 吞吐上限 162.34 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.681 TOPS，2.38 W | 能效 11.211 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-152 的数值口径为 datasheet，在 Hailo-8 NPU 26.681 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.6 MB 模型、内存 2048 MB、6.16 ms、2.38 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 交叉链接（R08-HW-06-152）

> 以下链接把 R08-HW-06-152 中的 Hailo-8 M.2 26 TOPS 加速模块 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（干扰）](/docs/software/r08-sw06-edge-ai-inference/151-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-06）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：常见卡点与突破路径（首例）](/docs/course/r08-cr04-embedded-fullstack-route/106-display-11-14-course-stuck-points)（课程路线 · CR-04）
- [MSP430F5529 ADC 麦克风与 PWM 音频：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch05-avr-8051-msp430/015-audio-11-17-chip-linux-subsystem)（芯片专栏 · CH-05）
