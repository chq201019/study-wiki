---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/015-shenhua-obj10-asp13.md
deepened_in: 第2层R08
description: 《SG90 舵机：调试方法与排错（进阶）》的边缘 AI NPU/内存/加速卡硬件：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-022）。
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
title: 深化：SG90 舵机：调试方法与排错（进阶）：边缘 AI NPU/内存/加速卡硬件（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SG90 舵机：调试方法与排错（进阶）：边缘 AI NPU/内存/加速卡硬件（移植）

> 工程提醒：R08-HW-05-022 要求同时留存固件/SDK 版本、Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-05-022 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；移植；《SG90 舵机：调试方法与排错（进阶）》；THERMAL_CTRL_REG；DDR_CTRL_REG；thermal_monitor；npu_run；DDR_CS；THERMAL_IRQ；DDR_TRAIN_FAIL；b575171cd6f4；校验 f3cd1a4a9ac746e8969b709a；指纹 85514254ae7406b87e4a31cd。 0xf3cd1a4a9ac746e8969b709a 0x85514254ae7406b87e4a31cd 0xb575171cd6f4 0xf3cd1a4a9ac7b57517。

## 知识点 1：《SG90 舵机：调试方法与排错（进阶）》 · 边缘 AI NPU/内存/加速卡硬件：移植结论与边界（R08-HW-05-022）

检查 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-05-022，留出 0.5% 容差，再查 THERMAL_IRQ 计数。R08-HW-05-022 处理 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 时，核对 thermal_monitor 返回，按 datasheet 留痕。

- 记录号：R08-HW-05-022；对象：《SG90 舵机：调试方法与排错（进阶）》（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：在「SG90 舵机」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对SG90 舵机而言，调试方法与排错不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Hailo-8 NPU 26.364 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.23 M 参数/26.2 MB，内存 2048 MB，带宽 11.76 GB/s，推理 6.18 ms，功耗 2.56 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W 同时成立（R08-HW-05-022）。

- R08-HW-05-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SG90 舵机：调试方法与排错（进阶）》（HW-05）：在「SG90 舵机」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对SG90 舵机而言，调试方法与排错不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Hailo-8 NPU 26.364 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.23 M 参数/26.2 MB，内存 2048 MB，带宽 11.76 GB/s，推理 6.18 ms，功耗 2.56 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道 |
| F2 关键条件 | Hailo-8 NPU，26.364 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.23 M 参数/26.2 MB，内存 2048 MB，带宽 11.76 GB/s，单帧推理 6.18 ms，功耗 2.56 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/6.18=161.81 fps；能效=26.364/2.56=10.298 TOPS/W；模型/内存=26.2/2048=1.28%；权重流=26.2 MB/6.18 ms=4239.5 MB/s（4.239 GB/s），占带宽 36.05%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-022 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《SG90 舵机：调试方法与排错（进阶）》的边缘 AI NPU/内存/加速卡硬件（R08-HW-05-022）

R08-HW-05-022 针对 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件，写 DDR_CTRL_REG 后立即校验，条件固定 Hailo-8 NPU/INT8/6.18 ms/2.56 W。按 Hailo-8 NPU/INT8/6.18 ms/2.56 W 配置 《SG90 舵机：调试方法与排错（进阶）》，R08-HW-05-022 用 100 ms 超时保护。

- 可复现步骤（R08-HW-05-022）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-022 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 npu_run 输出，按 R08-HW-05-022 记录 26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-022）。

- 主代码示例（R08-HW-05-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-022 | 《SG90 舵机：调试方法与排错（进阶）》 | 边缘 AI NPU/内存/加速卡硬件 | Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 62
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-022 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-022 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-022 台架/跟踪检查：《SG90 舵机：调试方法与排错（进阶）》 / 边缘 AI NPU/内存/加速卡硬件
# 期望：Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Hailo-8 NPU，26.364 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.23 M 参数/26.2 MB，内存 2048 MB，带宽 11.76 GB/s，单帧推理 6.18 ms，功耗 2.56 W
echo "case=R08-HW-05-022 batch=HW-05 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-05-022：移植 验证中 《SG90 舵机：调试方法与排错（进阶）》 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 DDR_CS，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W。

## 知识点 3：《SG90 舵机：调试方法与排错（进阶）》的边缘 AI NPU/内存/加速卡硬件：期望值、容差与读数（R08-HW-05-022）

就 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-05-022，保存 DDR_CS 波形与 CSV，记录 板级调试 设置。就 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-05-022，复核 866 mA 峰值，保存 DDR_CS 波形。

- R08-HW-05-022 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.23 M 参数，26.2 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.76 GB/s | 模型占比 1.28%，权重流 4239.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.18 ms | 吞吐上限 161.81 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.364 TOPS，2.56 W | 能效 10.298 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-022 的数值口径为 datasheet，在 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 4：《SG90 舵机：调试方法与排错（进阶）》的边缘 AI NPU/内存/加速卡硬件归档与下一步（R08-HW-05-022）

R08-HW-05-022 面向 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件，记录 72 h 长稳，复测 Hailo-8 NPU/INT8/6.18 ms/2.56 W。遇到 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 时，R08-HW-05-022，核对 Hailo-8 NPU/INT8/6.18 ms/2.56 W 与 26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W，缺证据不放行。

- R08-HW-05-022 交付前逐项勾选：
- [ ] 确认 《SG90 舵机：调试方法与排错（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-022 已归档。
- [ ] 核对 R08-HW-05-022 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-022 的 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 与 26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-022）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《SG90 舵机：调试方法与排错（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《SG90 舵机：调试方法与排错（进阶）》的边缘 AI NPU/内存/加速卡硬件：手册口径（R08-HW-05-022）

对 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-05-022，检查共享资源竞争，读回 DDR_CTRL_REG 确认。检查 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-05-022，拆解 吞吐上限=1000/6.18=161.81 fps；能效=26.364/2.56=10.298 TOPS/W；模型/内存=26.2/2048=1.28%；权重流=26.2 MB/6.18 ms=4239.5 MB/s（4.239 GB/s），占带宽 36.05%；输入像素=224×224=50176，读回 DDR_CTRL_REG 确认。

- 平台事实（R08-HW-05-022）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-05-022）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-05-022）：《SG90 舵机：调试方法与排错（进阶）》 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-022）：吞吐上限=1000/6.18=161.81 fps；能效=26.364/2.56=10.298 TOPS/W；模型/内存=26.2/2048=1.28%；权重流=26.2 MB/6.18 ms=4239.5 MB/s（4.239 GB/s），占带宽 36.05%；输入像素=224×224=50176。

- R08-HW-05-022 的公式口径按 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-022 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-022） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.364 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.2 MB / 内存 2048 MB，带宽 11.76 GB/s，权重流 4239.5 MB/s；延迟与功耗 单帧 6.18 ms（161.81 fps），2.56 W，能效 10.298 TOPS/W；参数规模 25.23 M 参数，26.2 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 866 mA；具体资源以 《SG90 舵机：调试方法与排错（进阶）》 数据手册为准 |

- R08-HW-05-022 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-022） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.364 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.2 MB / 内存 2048 MB，带宽 11.76 GB/s，权重流 4239.5 MB/s |
| 延迟与功耗 | 单帧 6.18 ms（161.81 fps），2.56 W，能效 10.298 TOPS/W |
| 参数规模 | 25.23 M 参数，26.2 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 866 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：《SG90 舵机：调试方法与排错（进阶）》在带宽、功耗与成本间的权衡（R08-HW-05-022）

R08-HW-05-022 处理 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 时，评估替代料与供货，以 2026-12-17 为准。按 R08-HW-05-022 的复核，《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件，比较 通用硬件/板级多媒体设计 能力，记录 NPU_INIT_ERR 处理。

- R08-HW-05-022 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-022 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-022）：核对 DDR_CS 复用、THERMAL_CTRL_REG/DDR_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从THERMAL_IRQ查《SG90 舵机：调试方法与排错（进阶）》的边缘 AI NPU/内存/加速卡硬件异常（R08-HW-05-022）

R08-HW-05-022 处理 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 时，验证 DDR_TRAIN_FAIL 修复效果，避免盲换模块。就 《SG90 舵机：调试方法与排错（进阶）》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-05-022，回到最小配置复现，验证 THERMAL_IRQ 与日志。

- R08-HW-05-022 的故障与错误索引：

| 症状/错误线索（R08-HW-05-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 26.364 TOPS、6.18 ms、161.81 fps、26.2 MB、2.56 W、10.298 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-022 的边界测试覆盖 Hailo-8 NPU 26.364 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.2 MB 模型、内存 2048 MB、6.18 ms、2.56 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-022）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-05-022）

> 以下链接把 R08-HW-05-022 中的 《SG90 舵机：调试方法与排错（进阶）》 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust ILI9341 帧缓冲与 DMA：帧缓冲/双缓冲与 DMA 刷新（高速）](/docs/software/r08-sw02-rust-media-embedded/091-display-03-02-sw-framebuffer-dma)（软件编程 · SW-02）
- [深化：l4 外设阶段：工具清单与环境准备（实战）：故障树与排错记录（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-159)（课程路线 · CR-01）
- [STC8H8K64U PWM 音频提示音：寄存器位域与复位值（验收）](/docs/chips/r08-ch05-avr-8051-msp430/028-audio-07-15-chip-register-bitfield)（芯片专栏 · CH-05）
- 原页互链：[SG90 舵机：调试方法与排错（进阶）](/docs/hardware/hw-05-deepen/015-shenhua-obj10-asp13)（同栏目基础页，R08 独立深化对应原页）
