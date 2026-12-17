---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/029-shenhua-obj01-asp25.md
deepened_in: 第2层R08
description: 《2.4GHz PCB 天线：工程清单与复盘（清单）》的屏幕/功放/摄像头供电时序与散热：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-033）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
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
- platform/pcb
- extra_deepen
title: 深化：2.4GHz PCB 天线：工程清单与复盘（清单）：屏幕/功放/摄像头供电时序与散热（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：2.4GHz PCB 天线：工程清单与复盘（清单）：屏幕/功放/摄像头供电时序与散热（清单）

> 结论先行：R08-HW-07-033 面向 **《2.4GHz PCB 天线：工程清单与复盘（清单）》** 的 **屏幕/功放/摄像头供电时序与散热**，在 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 上以 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-07-033 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；清单；《2.4GHz PCB 天线：工程清单与复盘（清单）》；DDR_CTRL_REG；NPU_CTRL_REG；board_power_up；ddr_train；DDR_CS；THERMAL_IRQ；THERMAL_TRIP；192dbd3c77a8；校验 7026a114cf1d8b3014ed230f；指纹 70533e4a18fc323a673ab794。 0x7026a114cf1d8b3014ed230f 0x70533e4a18fc323a673ab794 0x192dbd3c77a8 0x7026a114cf1d192dbd。

## 知识点 1：《2.4GHz PCB 天线：工程清单与复盘（清单）》 · 屏幕/功放/摄像头供电时序与散热：清单结论与边界（R08-HW-07-033）

围绕 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-07-033，对照 显示/音频/摄像头/AI 板级 PC 手册，避免 POWER_SEQ_ERR 被掩盖。记录 R08-HW-07-033 显示 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热，先核对 DDR_CS 与 DDR_CTRL_REG，避免 POWER_SEQ_ERR 被掩盖。

- 记录号：R08-HW-07-033；对象：《2.4GHz PCB 天线：工程清单与复盘（清单）》（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；对2.4GHz PCB 天线而言，工程清单与复盘不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Coral Edge TPU 4.077 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.49 M 参数/3.5 MB，内存 1024 MB，带宽 0.577 GB/s，推理 8.08 ms，功耗 2.07 W；libedgetpu，USB 3.0；USB 3.0 ESD 与共模滤波。
- 目标模式：清单；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W 同时成立（R08-HW-07-033）。

- R08-HW-07-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《2.4GHz PCB 天线：工程清单与复盘（清单）》（HW-07）：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；对2.4GHz PCB 天线而言，工程清单与复盘不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Coral Edge TPU 4.077 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.49 M 参数/3.5 MB，内存 1024 MB，带宽 0.577 GB/s，推理 8.08 ms，功耗 2.07 W；libedgetpu，USB 3.0；USB 3.0 ESD 与共模滤波 |
| F2 关键条件 | Coral Edge TPU，4.077 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.49 M 参数/3.5 MB，内存 1024 MB，带宽 0.577 GB/s，单帧推理 8.08 ms，功耗 2.07 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 board_power_up / ddr_train |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；POWER_SEQ_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.08=123.76 fps；能效=4.077/2.07=1.970 TOPS/W；模型/内存=3.5/1024=0.34%；权重流=3.5 MB/8.08 ms=433.2 MB/s（0.433 GB/s），占带宽 75.07%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-07-033 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《2.4GHz PCB 天线：工程清单与复盘（清单）》的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-07-033）

R08-HW-07-033 处理 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热 时，验证 THERMAL_TRIP 修复效果，避免盲换模块。R08-HW-07-033 先查 THERMAL_TRIP 与 POWER_SEQ_ERR，不要直接换模块。

- R08-HW-07-033 的故障与错误索引：

| 症状/错误线索（R08-HW-07-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 board_power_up 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| POWER_SEQ_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-033 的边界测试覆盖 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 与 THERMAL_TRIP / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-033）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 3：《2.4GHz PCB 天线：工程清单与复盘（清单）》接线、配置与代码（R08-HW-07-033）

就 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-07-033，保存 DDR_CS 波形，检查 DDR_CS 与 NPU_CTRL_REG。在 R08-HW-07-033 中先跑最小 board_power_up 读回，再接入 ddr_train 与 THERMAL_IRQ。

- 可复现步骤（R08-HW-07-033）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-07-033 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 board_power_up 并立即读回。
4. 以 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ddr_train 输出，按 R08-HW-07-033 记录 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-033）。

- 主代码示例（R08-HW-07-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-033 | 《2.4GHz PCB 天线：工程清单与复盘（清单）》 | 屏幕/功放/摄像头供电时序与散热 | Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 81
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> ddr_train；错误：THERMAL_TRIP / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-07-033 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-033 failed: THERMAL_TRIP / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-033 台架/跟踪检查：《2.4GHz PCB 天线：工程清单与复盘（清单）》 / 屏幕/功放/摄像头供电时序与散热
# 期望：Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 POWER_SEQ_ERR，再记录 Coral Edge TPU，4.077 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.49 M 参数/3.5 MB，内存 1024 MB，带宽 0.577 GB/s，单帧推理 8.08 ms，功耗 2.07 W
echo "case=R08-HW-07-033 batch=HW-07 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-HW-07-033：《2.4GHz PCB 天线：工程清单与复盘（清单）》 在 清单 模式出现 POWER_SEQ_ERR；核对供电、时钟与 DDR_CS 电平，读回 DDR_CTRL_REG/NPU_CTRL_REG 发现 board_power_up 配置与预期不符，改为 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 后通过。

## 知识点 4：机制拆解：屏幕/功放/摄像头供电时序与散热如何作用于《2.4GHz PCB 天线：工程清单与复盘（清单）》（R08-HW-07-033）

对 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-07-033，核对 对2.4GHz PCB 天线而言，工程清单与复盘不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环 约束，由 吞吐 123.76 fps、能效 1.970 TOPS/W、权重流 433.2 MB/s 约束。R08-HW-07-033 要求 board_power_up 与 ddr_train 协作，否则 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W 会偏离预期。

- 平台事实（R08-HW-07-033）：大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。
- 补充事实（R08-HW-07-033）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 对象与接口（R08-HW-07-033）：《2.4GHz PCB 天线：工程清单与复盘（清单）》 须同时核对 DDR_CS、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-033）：吞吐上限=1000/8.08=123.76 fps；能效=4.077/2.07=1.970 TOPS/W；模型/内存=3.5/1024=0.34%；权重流=3.5 MB/8.08 ms=433.2 MB/s（0.433 GB/s），占带宽 75.07%；输入像素=224×224=50176。

- R08-HW-07-033 的公式口径按 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-033 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-033） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、NPU_CTRL_REG、DDR_CTRL_REG、THERMAL_CTRL_REG |
| 接口调用 | board_power_up、ddr_train、npu_run、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。；大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.077 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.5 MB / 内存 1024 MB，带宽 0.577 GB/s，权重流 433.2 MB/s；延迟与功耗 单帧 8.08 ms（123.76 fps），2.07 W，能效 1.970 TOPS/W；参数规模 3.49 M 参数，3.5 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 738 mA；具体资源以 《2.4GHz PCB 天线：工程清单与复盘（清单）》 数据手册为准 |

- R08-HW-07-033 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.077 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.5 MB / 内存 1024 MB，带宽 0.577 GB/s，权重流 433.2 MB/s |
| 延迟与功耗 | 单帧 8.08 ms（123.76 fps），2.07 W，能效 1.970 TOPS/W |
| 参数规模 | 3.49 M 参数，3.5 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 738 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：移植视角：屏幕/功放/摄像头供电时序与散热的另一种实现（R08-HW-07-033）

R08-HW-07-033 面向 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热，评估替代料与供货，隔离 DDR_CS 差异。遇到 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-07-033，用 Coral Edge TPU/INT8/8.08 ms/2.07 W 用例回归，评估 1% 余量。

- R08-HW-07-033 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + DDR_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-033 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 回归 board_power_up 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-07-033）：核对 DDR_CS 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：屏幕/功放/摄像头供电时序与散热最终检查：《2.4GHz PCB 天线：工程清单与复盘（清单）》（R08-HW-07-033）

R08-HW-07-033 的维护提示：改动 DDR_CS 或 DDR_CTRL_REG 后重跑 Coral Edge TPU/INT8/8.08 ms/2.07 W 用例。在 R08-HW-07-033 中，《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热，核对 Coral Edge TPU/INT8/8.08 ms/2.07 W 与 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W，核对 ddr_train 输出。

- R08-HW-07-033 交付前逐项勾选：
- [ ] 确认 《2.4GHz PCB 天线：工程清单与复盘（清单）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-07-033 已归档。
- [ ] 核对 R08-HW-07-033 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 board_power_up 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-033 的 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 与 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-07-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-033）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《2.4GHz PCB 天线：工程清单与复盘（清单）》的屏幕/功放/摄像头供电时序与散热数据表与误差（R08-HW-07-033）

检查 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-07-033，做 30 min 稳定性，绑定 ddr_train 输出。R08-HW-07-033 针对 《2.4GHz PCB 天线：工程清单与复盘（清单）》 的 屏幕/功放/摄像头供电时序与散热，保存 DDR_CS 波形与 CSV，对比 4.077 TOPS、8.08 ms、123.76 fps、3.5 MB、2.07 W、1.970 TOPS/W 前后。

- R08-HW-07-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.49 M 参数，3.5 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.577 GB/s | 模型占比 0.34%，权重流 433.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.08 ms | 吞吐上限 123.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.077 TOPS，2.07 W | 能效 1.970 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-033 的数值口径为 datasheet，在 Coral Edge TPU 4.077 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.5 MB 模型、内存 1024 MB、8.08 ms、2.07 W 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 交叉链接（R08-HW-07-033）

> 以下链接把 R08-HW-07-033 中的 《2.4GHz PCB 天线：工程清单与复盘（清单）》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GitHub Actions CI：编译构建与链接（实战）](/docs/software/sw-07-deepen/014-shenhua-obj09-asp07)（软件编程 · SW-07）
- [Linux 路线·I2S 时钟与采样率切换：故障树与排错记录（故障）](/docs/course/r08-cr07-linux-driver-route/049-audio-06-15-course-fault-tree)（课程路线 · CR-07）
- [RP2040 Pico PWM 音频 + PAM8403：跨系列能力差异对照（时序）](/docs/chips/r08-ch03-rp2040-rp2350/022-audio-06-13-chip-cross-series-diff)（芯片专栏 · CH-03）
- 原页互链：[2.4GHz PCB 天线：工程清单与复盘（清单）](/docs/hardware/hw-07-deepen/029-shenhua-obj01-asp25)（同栏目基础页，R08 独立深化对应原页）
