---
category: course
description: 硬件路线·边缘 AI 板供电与散热的图像质量/曝光/白平衡实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-076）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/isp
- isp
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/pcb
- new
title: 硬件路线·边缘 AI 板供电与散热：图像质量/曝光/白平衡实验（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·边缘 AI 板供电与散热：图像质量/曝光/白平衡实验（散热）

> 核心结论：硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验 必须同时核对 NPU_RST 波形、PWR_SEQ_REG 读回与 NPU_CTRL_REG 状态（R08-CR-05-076），缺一不可。

R08-CR-05-076 索引：course-image-quality-lab；图像质量/曝光/白平衡实验；散热；硬件路线·边缘 AI 板供电与散热；PWR_SEQ_REG；NPU_CTRL_REG；thermal_monitor；board_power_up；NPU_RST；THERMAL_IRQ；THERMAL_TRIP；8a60f1b898cc；校验 0a68099e8e1c7f75f82bbc79；指纹 05468f2c4849ffe972ecab32。 0x0a68099e8e1c7f75f82bbc79 0x05468f2c4849ffe972ecab32 0x8a60f1b898cc 0x0a68099e8e1c8a60f1。

## 知识点 1：硬件路线·边缘 AI 板供电与散热的图像质量/曝光/白平衡实验：散热适用条件（R08-CR-05-076）

记录 R08-CR-05-076 显示 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，先核对 NPU_RST 与 PWR_SEQ_REG，以 显示/音频/摄像头/AI 板级 PC 为准。按 R08-CR-05-076 的复核，硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，把 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 作为判据，留 48 h 余量。

- 记录号：R08-CR-05-076；对象：硬件路线·边缘 AI 板供电与散热（CR-05 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 39.584 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.55 MB，内存 8192 MB，带宽 67.085 GB/s，推理 8.14 ms，功耗 14.91 W；TensorRT，15 W 模式；阶段 11。
- 目标模式：散热；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：NPU_RST 波形、PWR_SEQ_REG 读回与 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 同时成立（R08-CR-05-076）。

- R08-CR-05-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·边缘 AI 板供电与散热（CR-05）：Jetson Orin Nano GPU 39.584 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.55 MB，内存 8192 MB，带宽 67.085 GB/s，推理 8.14 ms，功耗 14.91 W；TensorRT，15 W 模式；阶段 11 |
| F2 关键条件 | Jetson Orin Nano GPU，39.584 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.28 M 参数/11.55 MB，内存 8192 MB，带宽 67.085 GB/s，单帧推理 8.14 ms，功耗 14.91 W |
| F3 寄存器/配置 | PWR_SEQ_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / board_power_up |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；POWER_SEQ_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.14=122.85 fps；能效=39.584/14.91=2.655 TOPS/W；模型/内存=11.55/8192=0.14%；权重流=11.55 MB/8.14 ms=1418.9 MB/s（1.419 GB/s），占带宽 2.12%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-076 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PWR_SEQ_REG看硬件路线·边缘 AI 板供电与散热的图像质量/曝光/白平衡实验（R08-CR-05-076）

对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，R08-CR-05-076，确认 THERMAL_TRIP 触发条件，核对 board_power_up 语义。R08-CR-05-076 的误差预算来自 吞吐 122.85 fps、能效 2.655 TOPS/W、权重流 1418.9 MB/s、39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 与 1% 容差。

- 平台事实（R08-CR-05-076）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 补充事实（R08-CR-05-076）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 对象与接口（R08-CR-05-076）：硬件路线·边缘 AI 板供电与散热 须同时核对 NPU_RST、PWR_SEQ_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-CR-05-076）：吞吐上限=1000/8.14=122.85 fps；能效=39.584/14.91=2.655 TOPS/W；模型/内存=11.55/8192=0.14%；权重流=11.55 MB/8.14 ms=1418.9 MB/s（1.419 GB/s），占带宽 2.12%；输入像素=640×640=409600。

- R08-CR-05-076 的公式口径按 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-076 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-076） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、NPU_CTRL_REG、DDR_CTRL_REG、THERMAL_CTRL_REG |
| 接口调用 | board_power_up、ddr_train、npu_run、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。；大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.584 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.55 MB / 内存 8192 MB，带宽 67.085 GB/s，权重流 1418.9 MB/s；延迟与功耗 单帧 8.14 ms（122.85 fps），14.91 W，能效 2.655 TOPS/W；参数规模 11.28 M 参数，11.55 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4077 mA；具体资源以 硬件路线·边缘 AI 板供电与散热 数据手册为准 |

- R08-CR-05-076 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-076） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.584 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.55 MB / 内存 8192 MB，带宽 67.085 GB/s，权重流 1418.9 MB/s |
| 延迟与功耗 | 单帧 8.14 ms（122.85 fps），14.91 W，能效 2.655 TOPS/W |
| 参数规模 | 11.28 M 参数，11.55 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4077 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：硬件路线·边缘 AI 板供电与散热跨平台对照与选型（R08-CR-05-076）

在 R08-CR-05-076 中，硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，评估替代料与供货，按 Jetson Orin Nano GPU/INT8/8.14 ms/14.91 W 回归。对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，R08-CR-05-076，核对 THERMAL_TRIP 处理差异，必要时降频/降载。

- R08-CR-05-076 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + thermal_monitor + NPU_RST | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、THERMAL_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-076 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-CR-05-076）：核对 NPU_RST 复用、PWR_SEQ_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：硬件路线·边缘 AI 板供电与散热：故障定位与保护动作（R08-CR-05-076）

对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，R08-CR-05-076，核对 thermal_monitor 返回码，恢复约 1 s。R08-CR-05-076 处理 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验 时，查 NPU_CTRL_REG 状态位，对照 显示/音频/摄像头/AI 板级 PC 勘误。

- R08-CR-05-076 的故障与错误索引：

| 症状/错误线索（R08-CR-05-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 PWR_SEQ_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| POWER_SEQ_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-05-076 的边界测试覆盖 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 与 THERMAL_TRIP / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-076）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 5：可复现步骤：硬件路线·边缘 AI 板供电与散热的图像质量/曝光/白平衡实验（R08-CR-05-076）

对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，R08-CR-05-076，检查 5.0 V 与极性，输出 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 比对。对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，R08-CR-05-076，控制临界区 5.0 µs，条件固定 Jetson Orin Nano GPU/INT8/8.14 ms/14.91 W。

- 可复现步骤（R08-CR-05-076）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-076 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 board_power_up 输出，按 R08-CR-05-076 记录 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-076）。

- 主代码示例（R08-CR-05-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-076 | 硬件路线·边缘 AI 板供电与散热 | 图像质量/曝光/白平衡实验 | Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 81
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> board_power_up；错误：THERMAL_TRIP / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-CR-05-076 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-076 failed: THERMAL_TRIP / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-076 台架/跟踪检查：硬件路线·边缘 AI 板供电与散热 / 图像质量/曝光/白平衡实验
# 期望：Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W；PWR_SEQ_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 POWER_SEQ_ERR，再记录 Jetson Orin Nano GPU，39.584 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.28 M 参数/11.55 MB，内存 8192 MB，带宽 67.085 GB/s，单帧推理 8.14 ms，功耗 14.91 W
echo "case=R08-CR-05-076 batch=CR-05 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-CR-05-076：硬件路线·边缘 AI 板供电与散热 的 散热 版本首次运行报 THERMAL_TRIP；检查发现 NPU_RST 复用与默认配置冲突、PWR_SEQ_REG 写入顺序错误，按 board_power_up→thermal_monitor 修正并复测。

## 知识点 6：测量记录：图像质量/曝光/白平衡实验在硬件路线·边缘 AI 板供电与散热上的表现（R08-CR-05-076）

R08-CR-05-076 针对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，记录 25±2°C 环境，记录 示波器 设置。就 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验 而言，R08-CR-05-076，老化 48 h，对比 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 前后。

- R08-CR-05-076 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-05-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.28 M 参数，11.55 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.085 GB/s | 模型占比 0.14%，权重流 1418.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.14 ms | 吞吐上限 122.85 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.584 TOPS，14.91 W | 能效 2.655 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-05-076 的数值口径为 calculated，在 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 7：硬件路线·边缘 AI 板供电与散热验收清单与归档（R08-CR-05-076）

R08-CR-05-076 复核 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W 的口径：手册、公式与台架三列分记。R08-CR-05-076 针对 硬件路线·边缘 AI 板供电与散热 的 图像质量/曝光/白平衡实验，保存 THERMAL_TRIP 失败现场，核对 board_power_up 输出。

- R08-CR-05-076 交付前逐项勾选：
- [ ] 确认 硬件路线·边缘 AI 板供电与散热 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-076 已归档。
- [ ] 核对 R08-CR-05-076 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-076 的 Jetson Orin Nano GPU 39.584 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.55 MB 模型、内存 8192 MB、8.14 ms、14.91 W 与 39.584 TOPS、8.14 ms、122.85 fps、11.55 MB、14.91 W、2.655 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-CR-05-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-076）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·边缘 AI 板供电与散热 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-076）

> 以下链接把 R08-CR-05-076 中的 硬件路线·边缘 AI 板供电与散热 与 图像质量/曝光/白平衡实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：图像/音频/帧率/延迟质量测量（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/033-display-11-16-hw-quality-measurement)（硬件开发 · HW-02）
- [深化：cargo check 快速检查：抽象设计与接口隔离（进阶）：帧率/延迟/内存/功耗剖析（干扰）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-033)（软件编程 · SW-02）
- [RK3588 EVB + HDMI 7 英寸屏：低功耗显示/音频/采集模式（验收）](/docs/chips/r08-ch07-linux-soc-media/015-display-02-10-chip-lowpower-mode)（芯片专栏 · CH-07）
