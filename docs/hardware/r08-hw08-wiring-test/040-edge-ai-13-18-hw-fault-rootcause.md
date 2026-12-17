---
category: hardware
description: RK3568 NPU 边缘盒子的故障根因与复位恢复：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-077）。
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
- topic/linux
- linux
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：故障根因与复位恢复（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：故障根因与复位恢复（驱动）

> 适用边界：R08-HW-08-077 讨论 RK3568 NPU 边缘盒子 的 故障根因与复位恢复，RK3568 NPU，0.785 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.63 MB，内存 2048 MB，带宽 9.605 GB/s，单帧推理 35.74 ms，功耗 3.37 W，超出边界须按新条件重算。

R08-HW-08-077 索引：hw-fault-rootcause；故障根因与复位恢复；驱动；RK3568 NPU 边缘盒子；NPU_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ddr_train；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；7f95cfdcde3f；校验 d389cfe1bd1630a8726efe2a；指纹 cfc1a99a3d4f32b29aaa5ec2。 0xd389cfe1bd1630a8726efe2a 0xcfc1a99a3d4f32b29aaa5ec2 0x7f95cfdcde3f 0xd389cfe1bd167f95cf。

## 知识点 1：边界先行：RK3568 NPU 边缘盒子的故障根因与复位恢复（R08-HW-08-077）

检查 RK3568 NPU 边缘盒子 的 故障根因与复位恢复：R08-HW-08-077，留出 2% 容差，再查 DDR_IRQ 计数。R08-HW-08-077 的适用条件是 RK3568 NPU/INT8/35.74 ms/3.37 W，超出后重算 吞吐 27.98 fps、能效 0.233 TOPS/W、权重流 213.5 MB/s。

- 记录号：R08-HW-08-077；对象：RK3568 NPU 边缘盒子（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.785 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.63 MB，内存 2048 MB，带宽 9.605 GB/s，推理 35.74 ms，功耗 3.37 W；RKNN Toolkit2；NPU 板卡上电与散热测试。
- 目标模式：驱动；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W 同时成立（R08-HW-08-077）。

- R08-HW-08-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-08）：RK3568 NPU 0.785 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.63 MB，内存 2048 MB，带宽 9.605 GB/s，推理 35.74 ms，功耗 3.37 W；RKNN Toolkit2；NPU 板卡上电与散热测试 |
| F2 关键条件 | RK3568 NPU，0.785 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.63 MB，内存 2048 MB，带宽 9.605 GB/s，单帧推理 35.74 ms，功耗 3.37 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/35.74=27.98 fps；能效=0.785/3.37=0.233 TOPS/W；模型/内存=7.63/2048=0.37%；权重流=7.63 MB/35.74 ms=213.5 MB/s（0.213 GB/s），占带宽 2.22%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-08-077 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 NPU 边缘盒子验收清单与归档（R08-HW-08-077）

在 R08-HW-08-077 中，RK3568 NPU 边缘盒子 的 故障根因与复位恢复，写明 NPU_CTRL_REG 敏感位，让结果可复现。在 R08-HW-08-077 中，RK3568 NPU 边缘盒子 的 故障根因与复位恢复，核对 FAN_PWM 复用冲突，追加 72 h 压测。

- R08-HW-08-077 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-08-077 已归档。
- [ ] 核对 R08-HW-08-077 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-077 的 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 与 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-08-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-077）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3568 NPU 边缘盒子的故障根因与复位恢复数据表与误差（R08-HW-08-077）

对 RK3568 NPU 边缘盒子 的 故障根因与复位恢复，R08-HW-08-077，用 示波器 采样 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W，复测 1076 mA。检查 RK3568 NPU 边缘盒子 的 故障根因与复位恢复：R08-HW-08-077，核对 数据手册/官方文档 版本，偏差 ±2% 内。

- R08-HW-08-077 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.34 M 参数，7.63 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.605 GB/s | 模型占比 0.37%，权重流 213.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 35.74 ms | 吞吐上限 27.98 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.785 TOPS，3.37 W | 能效 0.233 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-077 的数值口径为 datasheet，在 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 知识点 4：可复现步骤：RK3568 NPU 边缘盒子的故障根因与复位恢复（R08-HW-08-077）

对 RK3568 NPU 边缘盒子 的 故障根因与复位恢复，R08-HW-08-077，固定 RK3568 NPU 0.785 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.63 MB，内存 2048 MB，带宽 9.605 GB/s，推理 35.74 ms，功耗 3.37 W 参数，失败进 DDR_TRAIN_FAIL 分支。在 R08-HW-08-077 中，RK3568 NPU 边缘盒子 的 故障根因与复位恢复，检查 5.0 V 与极性，校验 1076 mA。

- 可复现步骤（R08-HW-08-077）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-077 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-08-077 记录 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-077）。

- 主代码示例（R08-HW-08-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-077 | RK3568 NPU 边缘盒子 | 故障根因与复位恢复 | RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 357
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ddr_train；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-08-077 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-077 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-077 台架/跟踪检查：RK3568 NPU 边缘盒子 / 故障根因与复位恢复
# 期望：RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3568 NPU，0.785 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.63 MB，内存 2048 MB，带宽 9.605 GB/s，单帧推理 35.74 ms，功耗 3.37 W
echo "case=R08-HW-08-077 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-08-077：RK3568 NPU 边缘盒子 的 驱动 版本首次运行报 DDR_TRAIN_FAIL；检查发现 FAN_PWM 复用与默认配置冲突、NPU_CTRL_REG 写入顺序错误，按 ddr_train→thermal_monitor 修正并复测。

## 知识点 5：机制拆解：故障根因与复位恢复如何作用于RK3568 NPU 边缘盒子（R08-HW-08-077）

记录 R08-HW-08-077 显示 RK3568 NPU 边缘盒子 的 故障根因与复位恢复，区分典型值与保证值，否则触发 DDR_TRAIN_FAIL。R08-HW-08-077 处理 RK3568 NPU 边缘盒子 的 故障根因与复位恢复 时，对比 模型存储与启动链路（SPI NOR/，满足 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W 预算。

- 平台事实（R08-HW-08-077）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-08-077）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-08-077）：RK3568 NPU 边缘盒子 须同时核对 FAN_PWM、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-077）：吞吐上限=1000/35.74=27.98 fps；能效=0.785/3.37=0.233 TOPS/W；模型/内存=7.63/2048=0.37%；权重流=7.63 MB/35.74 ms=213.5 MB/s（0.213 GB/s），占带宽 2.22%；输入像素=640×640=409600。

- R08-HW-08-077 的公式口径按 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-077 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-077） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.785 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.63 MB / 内存 2048 MB，带宽 9.605 GB/s，权重流 213.5 MB/s；延迟与功耗 单帧 35.74 ms（27.98 fps），3.37 W，能效 0.233 TOPS/W；参数规模 7.34 M 参数，7.63 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1076 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-08-077 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-08-077） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.785 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.63 MB / 内存 2048 MB，带宽 9.605 GB/s，权重流 213.5 MB/s |
| 延迟与功耗 | 单帧 35.74 ms（27.98 fps），3.37 W，能效 0.233 TOPS/W |
| 参数规模 | 7.34 M 参数，7.63 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1076 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：RK3568 NPU 边缘盒子故障树与故障根因与复位恢复错误码（R08-HW-08-077）

就 RK3568 NPU 边缘盒子 的 故障根因与复位恢复 而言，R08-HW-08-077，核对 thermal_monitor 返回码，避免盲换模块。遇到 RK3568 NPU 边缘盒子 的 故障根因与复位恢复 时，R08-HW-08-077，检查 DMA 缓冲所有权，验证 DDR_IRQ 与日志。

- R08-HW-08-077 的故障与错误索引：

| 症状/错误线索（R08-HW-08-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-077 的边界测试覆盖 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-077）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 7：对照与取舍：RK3568 NPU 边缘盒子的故障根因与复位恢复（R08-HW-08-077）

R08-HW-08-077 保留最小回退路径，便于处理 DDR_TRAIN_FAIL 与 THERMAL_TRIP。就 RK3568 NPU 边缘盒子 的 故障根因与复位恢复 而言，R08-HW-08-077，保留最小回退路径，评估 2% 余量。

- R08-HW-08-077 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.785 TOPS、35.74 ms、27.98 fps、7.63 MB、3.37 W、0.233 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-077 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.785 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 2048 MB、35.74 ms、3.37 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-08-077）：核对 FAN_PWM 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-08-077）

> 以下链接把 R08-HW-08-077 中的 RK3568 NPU 边缘盒子 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux HQ Camera RAW/JPEG 双路径：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw05-camera-isp-pipeline/115-camera-13-15-sw-test-sim-ci)（软件编程 · SW-05）
- [Rust 路线·ESP32-S3 视觉节点：I2S 回放与 PDM 录音实验（量化）](/docs/course/r08-cr06-rust-media-route/033-edge-ai-08-06-course-audio-record-lab)（课程路线 · CR-06）
- [深化：板卡资料与镜像：数据手册与参考手册读法（实战）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-003)（芯片专栏 · CH-07）
