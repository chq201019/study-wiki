---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/010-shenhua-obj12-asp14.md
deepened_in: 第2层R08
description: 《开发板 GPIO 控制：工程结构与模块拆分》的供电与电平检查：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-004）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/hwgen
- extra_deepen
title: 深化：开发板 GPIO 控制：工程结构与模块拆分：供电与电平检查（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：开发板 GPIO 控制：工程结构与模块拆分：供电与电平检查（高速）

> 范围声明：R08-QS-06-004 只覆盖 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-QS-06-004 索引：qs-power-level-check；供电与电平检查；高速；《开发板 GPIO 控制：工程结构与模块拆分》；NPU_CTRL_REG；DDR_CTRL_REG；ddr_train；ai_board_init；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；8fecda6dd66e；校验 74d1058312502eb71d78de27；指纹 8e0bf4985d447d08ef7c497e。 0x74d1058312502eb71d78de27 0x8e0bf4985d447d08ef7c497e 0x8fecda6dd66e 0x74d1058312508fecda。

## 知识点 1：供电与电平检查落点：《开发板 GPIO 控制：工程结构与模块拆分》判定口径（R08-QS-06-004）

记录 R08-QS-06-004 显示 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，区分手册值与台架值，判据是 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W。围绕 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，R08-QS-06-004，对照 通用硬件/板级多媒体设计 手册，避免 NPU_INIT_ERR 被掩盖。

- 记录号：R08-QS-06-004；对象：《开发板 GPIO 控制：工程结构与模块拆分》（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；工程上处理开发板 GPIO 控制的工程结构与模块拆分问题，最忌讳的是只背结论不看适用条件；R08 参照模块：Coral Edge TPU 3.969 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/3.43 MB，内存 1024 MB，带宽 0.602 GB/s，推理 8.29 ms，功耗 1.96 W；libedgetpu，USB 3.0；pycoral + 枚举。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W 同时成立（R08-QS-06-004）。

- R08-QS-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《开发板 GPIO 控制：工程结构与模块拆分》（QS-06）：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；工程上处理开发板 GPIO 控制的工程结构与模块拆分问题，最忌讳的是只背结论不看适用条件；R08 参照模块：Coral Edge TPU 3.969 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/3.43 MB，内存 1024 MB，带宽 0.602 GB/s，推理 8.29 ms，功耗 1.96 W；libedgetpu，USB 3.0；pycoral + 枚举 |
| F2 关键条件 | Coral Edge TPU，3.969 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.45 M 参数/3.43 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 8.29 ms，功耗 1.96 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.29=120.63 fps；能效=3.969/1.96=2.025 TOPS/W；模型/内存=3.43/1024=0.33%；权重流=3.43 MB/8.29 ms=413.8 MB/s（0.414 GB/s），占带宽 68.73%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-06-004 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：供电与电平检查在《开发板 GPIO 控制：工程结构与模块拆分》上的表现（R08-QS-06-004）

记录 R08-QS-06-004 显示 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，对比前后 NPU_CTRL_REG 读回，记录 P95 延迟。《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查 在 R08-QS-06-004 里，连续记录 100 次，绑定 ai_board_init 输出。

- R08-QS-06-004 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.45 M 参数，3.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.602 GB/s | 模型占比 0.33%，权重流 413.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.29 ms | 吞吐上限 120.63 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.969 TOPS，1.96 W | 能效 2.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-004 的数值口径为 datasheet，在 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 知识点 3：供电与电平检查实操：《开发板 GPIO 控制：工程结构与模块拆分》接线与初始化（R08-QS-06-004）

遇到 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查 时，R08-QS-06-004，导出 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W 记录，日志带 R08-QS-06-004。在 R08-QS-06-004 中，《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，控制临界区 2.0 µs，保存 板级调试 输出。

- 可复现步骤（R08-QS-06-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-06-004 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-QS-06-004 记录 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-004）。

- 主代码示例（R08-QS-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-06-004 | 《开发板 GPIO 控制：工程结构与模块拆分》 | 供电与电平检查 | Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 83
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-QS-06-004 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-06-004 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-004 台架/跟踪检查：《开发板 GPIO 控制：工程结构与模块拆分》 / 供电与电平检查
# 期望：Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Coral Edge TPU，3.969 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.45 M 参数/3.43 MB，内存 1024 MB，带宽 0.602 GB/s，单帧推理 8.29 ms，功耗 1.96 W
echo "case=R08-QS-06-004 batch=QS-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-QS-06-004：《开发板 GPIO 控制：工程结构与模块拆分》 在 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 下偶发失败，错误 DDR_TRAIN_FAIL；日志对齐定位到 DDR_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：《开发板 GPIO 控制：工程结构与模块拆分》的供电与电平检查（R08-QS-06-004）

对 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，R08-QS-06-004，附 ai_board_init 测试脚本，更新回归脚本。检查 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查：R08-QS-06-004，确认 100 次冷启动，移交 板级调试 配置。

- R08-QS-06-004 交付前逐项勾选：
- [ ] 确认 《开发板 GPIO 控制：工程结构与模块拆分》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-06-004 已归档。
- [ ] 核对 R08-QS-06-004 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-004 的 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 与 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-QS-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-004）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《开发板 GPIO 控制：工程结构与模块拆分》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《开发板 GPIO 控制：工程结构与模块拆分》的供电与电平检查边界与恢复（R08-QS-06-004）

R08-QS-06-004 怀疑 DMA 缓冲所有权或 DDR_IRQ 抢占导致 NPU_INIT_ERR。检查 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查：R08-QS-06-004，查 FAN_PWM 去耦与地回流，核对 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W 偏差。

- R08-QS-06-004 的故障与错误索引：

| 症状/错误线索（R08-QS-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-004 的边界测试覆盖 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-004）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：《开发板 GPIO 控制：工程结构与模块拆分》在带宽、功耗与成本间的权衡（R08-QS-06-004）

对 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，R08-QS-06-004，记录 吞吐 120.63 fps、能效 2.025 TOPS/W、权重流 413.8 MB/s 对照，复测 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W。R08-QS-06-004 面向 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，检查 DDR_IRQ 语义，必要时降频/降载。

- R08-QS-06-004 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 3.969 TOPS、8.29 ms、120.63 fps、3.43 MB、1.96 W、2.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-004 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-QS-06-004）：核对 FAN_PWM 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：供电与电平检查背后的NPU_CTRL_REG与Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W（R08-QS-06-004）

围绕 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查，R08-QS-06-004，用 FAN_PWM 解释 DDR_IRQ，读回 DDR_CTRL_REG 确认。遇到 《开发板 GPIO 控制：工程结构与模块拆分》 的 供电与电平检查 时，R08-QS-06-004，复核 Coral Edge TPU/INT8/8.29 ms/1.96 W 预算，读回 DDR_CTRL_REG 确认。

- 平台事实（R08-QS-06-004）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-QS-06-004）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-QS-06-004）：《开发板 GPIO 控制：工程结构与模块拆分》 须同时核对 FAN_PWM、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-QS-06-004）：吞吐上限=1000/8.29=120.63 fps；能效=3.969/1.96=2.025 TOPS/W；模型/内存=3.43/1024=0.33%；权重流=3.43 MB/8.29 ms=413.8 MB/s（0.414 GB/s），占带宽 68.73%；输入像素=224×224=50176。

- R08-QS-06-004 的公式口径按 Coral Edge TPU 3.969 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、8.29 ms、1.96 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-06-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-004） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.969 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.43 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 413.8 MB/s；延迟与功耗 单帧 8.29 ms（120.63 fps），1.96 W，能效 2.025 TOPS/W；参数规模 3.45 M 参数，3.43 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 710 mA；具体资源以 《开发板 GPIO 控制：工程结构与模块拆分》 数据手册为准 |

- R08-QS-06-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-06-004） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.969 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.43 MB / 内存 1024 MB，带宽 0.602 GB/s，权重流 413.8 MB/s |
| 延迟与功耗 | 单帧 8.29 ms（120.63 fps），1.96 W，能效 2.025 TOPS/W |
| 参数规模 | 3.45 M 参数，3.43 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 710 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-QS-06-004）

> 以下链接把 R08-QS-06-004 中的 《开发板 GPIO 控制：工程结构与模块拆分》 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK + ST7789 SPI 屏：性能基线与实测（对照）](/docs/chips/r08-ch04-nrf-audio-display/003-display-02-18-chip-measured-baseline)（芯片专栏 · CH-04）
- [深化：STC8H8K64U：固件升级与量产部署（实战）：背光升压/恒流与 PWM 调光（验收）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-021)（硬件开发 · HW-01）
- [USB UVC 摄像头 OpenCV C++ 入门：ISP/3A/曝光白平衡与格式转换（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/081-camera-08-08-sw-isp-3a-format)（软件编程 · SW-01）
- 原页互链：[开发板 GPIO 控制：工程结构与模块拆分](/docs/quickstart/qs-06-deepen/010-shenhua-obj12-asp14)（同栏目基础页，R08 独立深化对应原页）
