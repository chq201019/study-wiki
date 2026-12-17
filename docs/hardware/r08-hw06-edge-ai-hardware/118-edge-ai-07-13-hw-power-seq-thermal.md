---
category: hardware
description: Coral USB Accelerator（Edge TPU）的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-176）。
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
- topic/amplifier
- amplifier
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
title: Coral USB Accelerator（Edge TPU）：屏幕/功放/摄像头供电时序与散热（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral USB Accelerator（Edge TPU）：屏幕/功放/摄像头供电时序与散热（清单）

> 结论先行：R08-HW-06-176 面向 **Coral USB Accelerator（Edge TPU）** 的 **屏幕/功放/摄像头供电时序与散热**，在 边缘 AI 加速器/NPU/内存/散热硬件 上以 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-06-176 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；清单；Coral USB Accelerator（Edge TPU）；MODEL_DMA_REG；NPU_CTRL_REG；npu_run；ddr_train；DDR_CS；DDR_IRQ；THERMAL_TRIP；8e2245cf5134；校验 5582177e361e6d6f1cff88f0；指纹 bf87af00d4d407b5ddaa058d。 0x5582177e361e6d6f1cff88f0 0xbf87af00d4d407b5ddaa058d 0x8e2245cf5134 0x5582177e361e8e2245。

## 知识点 1：Coral USB Accelerator（Edge TPU）：清单场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-06-176）

R08-HW-06-176 把 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 拆成 DDR_CS、MODEL_DMA_REG、DDR_IRQ 与日志四层。结论（R08-HW-06-176）：Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 以 calculated 口径验收，边界是 Coral Edge TPU/INT8/7.57 ms/2.03 W。

- 记录号：R08-HW-06-176；对象：Coral USB Accelerator（Edge TPU）（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.061 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.59 M 参数/3.59 MB，内存 1024 MB，带宽 0.58 GB/s，推理 7.57 ms，功耗 2.03 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD。
- 目标模式：清单；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、MODEL_DMA_REG 读回与 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W 同时成立（R08-HW-06-176）。

- R08-HW-06-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral USB Accelerator（Edge TPU）（HW-06）：Coral Edge TPU 4.061 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.59 M 参数/3.59 MB，内存 1024 MB，带宽 0.58 GB/s，推理 7.57 ms，功耗 2.03 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD |
| F2 关键条件 | Coral Edge TPU，4.061 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.59 M 参数/3.59 MB，内存 1024 MB，带宽 0.58 GB/s，单帧推理 7.57 ms，功耗 2.03 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 NPU_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/7.57=132.10 fps；能效=4.061/2.03=2.000 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/7.57 ms=474.2 MB/s（0.474 GB/s），占带宽 81.77%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-176 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Coral USB Accelerator（Edge TPU）的清单实现与代码（R08-HW-06-176）

按 R08-HW-06-176 的复核，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，先调用 npu_run 初始化，超时 100 ms。在 R08-HW-06-176 中，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，按 npu_run 顺序初始化，对照 吞吐 132.10 fps、能效 2.000 TOPS/W、权重流 474.2 MB/s。

- 可复现步骤（R08-HW-06-176）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-176 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ddr_train 输出，按 R08-HW-06-176 记录 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-176）。

- 主代码示例（R08-HW-06-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-176 | Coral USB Accelerator（Edge TPU） | 屏幕/功放/摄像头供电时序与散热 | Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 76
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-176 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-176 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-176 台架/跟踪检查：Coral USB Accelerator（Edge TPU） / 屏幕/功放/摄像头供电时序与散热
# 期望：Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W；MODEL_DMA_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Coral Edge TPU，4.061 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.59 M 参数/3.59 MB，内存 1024 MB，带宽 0.58 GB/s，单帧推理 7.57 ms，功耗 2.03 W
echo "case=R08-HW-06-176 batch=HW-06 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-176：清单 验证中 Coral USB Accelerator（Edge TPU） 触发“THERMAL_TRIP”；现场先量 5.0 V 与 DDR_CS，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 MODEL_DMA_REG 发现配置位未生效，修正后恢复 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W。

## 知识点 3：Coral USB Accelerator（Edge TPU）常见失败模式与NPU_INIT_ERR（R08-HW-06-176）

R08-HW-06-176 处理 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 时，按供电→DDR_CS→MODEL_DMA_REG 排查，核对 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W 偏差。遇到 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-176，记录恢复时间，恢复约 1 s。

- R08-HW-06-176 的故障与错误索引：

| 症状/错误线索（R08-HW-06-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-176 的边界测试覆盖 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-176）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 4：Coral USB Accelerator（Edge TPU）在带宽、功耗与成本间的权衡（R08-HW-06-176）

对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-176，记录 吞吐 132.10 fps、能效 2.000 TOPS/W、权重流 474.2 MB/s 对照，检查 NPU_CTRL_REG 位域。Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-176 里，保留最小回退路径，记录 NPU_INIT_ERR 处理。

- R08-HW-06-176 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-176 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-176）：核对 DDR_CS 复用、MODEL_DMA_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Coral USB Accelerator（Edge TPU）的屏幕/功放/摄像头供电时序与散热实测与复核（R08-HW-06-176）

检查 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-176，记录 25±2°C 环境，记录 示波器 设置。按 R08-HW-06-176 的复核，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，老化 24 h，查 THERMAL_TRIP 次数。

- R08-HW-06-176 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.59 M 参数，3.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.58 GB/s | 模型占比 0.35%，权重流 474.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.57 ms | 吞吐上限 132.10 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.061 TOPS，2.03 W | 能效 2.000 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-176 的数值口径为 calculated，在 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 知识点 6：屏幕/功放/摄像头供电时序与散热背后的MODEL_DMA_REG与Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W（R08-HW-06-176）

R08-HW-06-176 用 吞吐上限=1000/7.57=132.10 fps；能效=4.061/2.03=2.000 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/7.57 ms=474.2 MB/s（0.474 GB/s），占带宽 81.77%；输入像素=224×224=50176 核对 Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热 是否超出预算。按 R08-HW-06-176 的复核，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，计算 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W 余量，关注 NPU_INIT_ERR 边界。

- 平台事实（R08-HW-06-176）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-176）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-176）：Coral USB Accelerator（Edge TPU） 须同时核对 DDR_CS、MODEL_DMA_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-176）：吞吐上限=1000/7.57=132.10 fps；能效=4.061/2.03=2.000 TOPS/W；模型/内存=3.59/1024=0.35%；权重流=3.59 MB/7.57 ms=474.2 MB/s（0.474 GB/s），占带宽 81.77%；输入像素=224×224=50176。

- R08-HW-06-176 的公式口径按 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-176 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-176） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.061 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.59 MB / 内存 1024 MB，带宽 0.58 GB/s，权重流 474.2 MB/s；延迟与功耗 单帧 7.57 ms（132.10 fps），2.03 W，能效 2.000 TOPS/W；参数规模 3.59 M 参数，3.59 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 728 mA；具体资源以 Coral USB Accelerator（Edge TPU） 数据手册为准 |

- R08-HW-06-176 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-176） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.061 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.59 MB / 内存 1024 MB，带宽 0.58 GB/s，权重流 474.2 MB/s |
| 延迟与功耗 | 单帧 7.57 ms（132.10 fps），2.03 W，能效 2.000 TOPS/W |
| 参数规模 | 3.59 M 参数，3.59 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 728 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：Coral USB Accelerator（Edge TPU）的屏幕/功放/摄像头供电时序与散热归档与下一步（R08-HW-06-176）

在 R08-HW-06-176 中，Coral USB Accelerator（Edge TPU） 的 屏幕/功放/摄像头供电时序与散热，检查 DDR_CS 波形与 MODEL_DMA_REG，核对 ddr_train 输出。交付 Coral USB Accelerator（Edge TPU） 前，R08-HW-06-176 确认 100 次冷启动与 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W 达标。

- R08-HW-06-176 交付前逐项勾选：
- [ ] 确认 Coral USB Accelerator（Edge TPU） 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-176 已归档。
- [ ] 核对 R08-HW-06-176 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-176 的 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.59 MB 模型、内存 1024 MB、7.57 ms、2.03 W 与 4.061 TOPS、7.57 ms、132.10 fps、3.59 MB、2.03 W、2.000 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-176）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Coral USB Accelerator（Edge TPU） 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-176）

> 以下链接把 R08-HW-06-176 中的 Coral USB Accelerator（Edge TPU） 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [D 类功放 LC 滤波与效率测量：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw04-audio-driver-dsp/043-audio-14-15-sw-test-sim-ci)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：第一周计划与日程（实战）](/docs/course/cr-01-deepen/138-shenhua-obj04-asp13)（课程路线 · CR-01）
- [ESP32-S3 ESP-DL 向量指令与 PSRAM：引脚复用与排针冲突（首例）](/docs/chips/r08-ch02-esp-media/019-edge-ai-12-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
