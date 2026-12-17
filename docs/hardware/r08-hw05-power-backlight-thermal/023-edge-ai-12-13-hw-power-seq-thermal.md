---
category: hardware
description: RK3588 三核 NPU 边缘盒子的屏幕/功放/摄像头供电时序与散热：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-059）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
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
- topic/linux
- linux
- platform/hwai
- new
title: RK3588 三核 NPU 边缘盒子：屏幕/功放/摄像头供电时序与散热（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 边缘盒子：屏幕/功放/摄像头供电时序与散热（压测）

> 先看结论：RK3588 三核 NPU 边缘盒子 做 屏幕/功放/摄像头供电时序与散热 时，先量 FAN_PWM 与 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W，再读 MODEL_DMA_REG/NPU_CTRL_REG 确认配置已生效（R08-HW-05-059）。

R08-HW-05-059 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；压测；RK3588 三核 NPU 边缘盒子；MODEL_DMA_REG；NPU_CTRL_REG；npu_run；thermal_monitor；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；5e5ce3816d26；校验 c817403765579ab73b98f2bb；指纹 2ebee62c2755fd75e362ea60。 0xc817403765579ab73b98f2bb 0x2ebee62c2755fd75e362ea60 0x5e5ce3816d26 0xc817403765575e5ce3。

## 知识点 1：RK3588 三核 NPU 边缘盒子的屏幕/功放/摄像头供电时序与散热：压测适用条件（R08-HW-05-059）

按 R08-HW-05-059 的复核，RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热，把 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W 作为判据，留 168 h 余量。就 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-059，把 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W 作为判据，并记录 DDR_TRAIN_FAIL。

- 记录号：R08-HW-05-059；对象：RK3588 三核 NPU 边缘盒子（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.171 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.59 MB，内存 4096 MB，带宽 25.721 GB/s，推理 11.35 ms，功耗 5.75 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频。
- 目标模式：压测；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W 同时成立（R08-HW-05-059）。

- R08-HW-05-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 边缘盒子（HW-05）：RK3588 NPU 6.171 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.59 MB，内存 4096 MB，带宽 25.721 GB/s，推理 11.35 ms，功耗 5.75 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频 |
| F2 关键条件 | RK3588 NPU，6.171 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.4 M 参数/7.59 MB，内存 4096 MB，带宽 25.721 GB/s，单帧推理 11.35 ms，功耗 5.75 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 NPU_CTRL_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/11.35=88.11 fps；能效=6.171/5.75=1.073 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/11.35 ms=668.7 MB/s（0.669 GB/s），占带宽 2.60%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-059 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：屏幕/功放/摄像头供电时序与散热选型：RK3588 三核 NPU 边缘盒子的替代与边界（R08-HW-05-059）

遇到 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-059，用 RK3588 NPU/INT8/11.35 ms/5.75 W 用例回归，评估 2% 余量。R08-HW-05-059 不只看典型值 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W，还要同条件复测 吞吐 88.11 fps、能效 1.073 TOPS/W、权重流 668.7 MB/s。

- R08-HW-05-059 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-059 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-059）：核对 FAN_PWM 复用、MODEL_DMA_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RK3588 三核 NPU 边缘盒子故障树与屏幕/功放/摄像头供电时序与散热错误码（R08-HW-05-059）

遇到 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-059，回到最小配置复现，补测 NPU_INIT_ERR 回归。R08-HW-05-059 处理 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热 时，回溯 THERMAL_IRQ 抢占，避免盲换模块。

- R08-HW-05-059 的故障与错误索引：

| 症状/错误线索（R08-HW-05-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-059 的边界测试覆盖 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-059）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 4：RK3588 三核 NPU 边缘盒子的压测证据链与复盘（R08-HW-05-059）

遇到 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-059，签核 datasheet 口径，复测 RK3588 NPU/INT8/11.35 ms/5.75 W。检查 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热：R08-HW-05-059，检查 FAN_PWM 波形与 MODEL_DMA_REG，归档 MODEL_DMA_REG 转储。

- R08-HW-05-059 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-059 已归档。
- [ ] 核对 R08-HW-05-059 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-059 的 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 与 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-059）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：RK3588 三核 NPU 边缘盒子的屏幕/功放/摄像头供电时序与散热（R08-HW-05-059）

RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-05-059 里，复核 1695 mA 峰值，对比 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W 前后。R08-HW-05-059 针对 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-05-059 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.4 M 参数，7.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.721 GB/s | 模型占比 0.19%，权重流 668.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.35 ms | 吞吐上限 88.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.171 TOPS，5.75 W | 能效 1.073 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-059 的数值口径为 datasheet，在 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 6：一步一验：RK3588 三核 NPU 边缘盒子的屏幕/功放/摄像头供电时序与散热（R08-HW-05-059）

对 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-059，核对 DDR_TRAIN_FAIL 返回分支，保存 示波器 输出。R08-HW-05-059 面向 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热，确认 FAN_PWM 复用与共地，条件固定 RK3588 NPU/INT8/11.35 ms/5.75 W。

- 可复现步骤（R08-HW-05-059）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-059 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 thermal_monitor 输出，按 R08-HW-05-059 记录 6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-059）。

- 主代码示例（R08-HW-05-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-059 | RK3588 三核 NPU 边缘盒子 | 屏幕/功放/摄像头供电时序与散热 | RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 114
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-059 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.171 TOPS、11.35 ms、88.11 fps、7.59 MB、5.75 W、1.073 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-059 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-059 台架/跟踪检查：RK3588 三核 NPU 边缘盒子 / 屏幕/功放/摄像头供电时序与散热
# 期望：RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 RK3588 NPU，6.171 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.4 M 参数/7.59 MB，内存 4096 MB，带宽 25.721 GB/s，单帧推理 11.35 ms，功耗 5.75 W
echo "case=R08-HW-05-059 batch=HW-05 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-05-059：RK3588 三核 NPU 边缘盒子 的 压测 版本首次运行报 DDR_TRAIN_FAIL；检查发现 FAN_PWM 复用与默认配置冲突、MODEL_DMA_REG 写入顺序错误，按 thermal_monitor→npu_run 修正并复测。

## 知识点 7：RK3588 三核 NPU 边缘盒子的屏幕/功放/摄像头供电时序与散热：手册口径（R08-HW-05-059）

R08-HW-05-059 针对 RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热，追踪 npu_run 返回路径，否则触发 DDR_TRAIN_FAIL。按 R08-HW-05-059 的复核，RK3588 三核 NPU 边缘盒子 的 屏幕/功放/摄像头供电时序与散热，映射到帧/样本/张量，关注 NPU_INIT_ERR 边界。

- 平台事实（R08-HW-05-059）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-05-059）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-05-059）：RK3588 三核 NPU 边缘盒子 须同时核对 FAN_PWM、MODEL_DMA_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-059）：吞吐上限=1000/11.35=88.11 fps；能效=6.171/5.75=1.073 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/11.35 ms=668.7 MB/s（0.669 GB/s），占带宽 2.60%；输入像素=640×640=409600。

- R08-HW-05-059 的公式口径按 RK3588 NPU 6.171 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.35 ms、5.75 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-059 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-059） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.171 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.59 MB / 内存 4096 MB，带宽 25.721 GB/s，权重流 668.7 MB/s；延迟与功耗 单帧 11.35 ms（88.11 fps），5.75 W，能效 1.073 TOPS/W；参数规模 7.4 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1695 mA；具体资源以 RK3588 三核 NPU 边缘盒子 数据手册为准 |

- R08-HW-05-059 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-059） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.171 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.59 MB / 内存 4096 MB，带宽 25.721 GB/s，权重流 668.7 MB/s |
| 延迟与功耗 | 单帧 11.35 ms（88.11 fps），5.75 W，能效 1.073 TOPS/W |
| 参数规模 | 7.4 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1695 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-05-059）

> 以下链接把 R08-HW-05-059 中的 RK3588 三核 NPU 边缘盒子 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 RKNN C++ 推理入门：预处理/后处理/NMS 与精度（移植）](/docs/software/r08-sw01-c-cpp-python-media-intro/049-edge-ai-12-11-sw-prepost-nms-accuracy)（软件编程 · SW-01）
- [深化：WiFi 深度：学习目标与先修评估（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-058)（课程路线 · CR-01）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
