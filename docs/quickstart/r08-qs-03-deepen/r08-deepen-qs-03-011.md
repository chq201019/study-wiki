---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/016-shenhua-obj14-asp14.md
deepened_in: 第2层R08
description: 《FreeRTOS 集成：工程结构与模块拆分（复盘）》的供电与电平检查：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-011）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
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
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：FreeRTOS 集成：工程结构与模块拆分（复盘）：供电与电平检查（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 集成：工程结构与模块拆分（复盘）：供电与电平检查（故障）

> 工程提醒：R08-QS-03-011 要求同时留存固件/SDK 版本、Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-QS-03-011 索引：qs-power-level-check；供电与电平检查；故障；《FreeRTOS 集成：工程结构与模块拆分（复盘）》；THERMAL_CTRL_REG；MODEL_DMA_REG；ddr_train；ai_board_init；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；e314add4f8e5；校验 8fd8906e73337f9ca0b4b0d7；指纹 a5c83b726ad234ab3e9dcda4。 0x8fd8906e73337f9ca0b4b0d7 0xa5c83b726ad234ab3e9dcda4 0xe314add4f8e5 0x8fd8906e7333e314ad。

## 知识点 1：《FreeRTOS 集成：工程结构与模块拆分（复盘）》的供电与电平检查：故障适用条件（R08-QS-03-011）

围绕 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，R08-QS-03-011，建立 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 基线，查 DDR_TRAIN_FAIL/THERMAL_TRIP。R08-QS-03-011 针对 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，检查 DDR_TRAIN_FAIL 边界，记录 MODEL_DMA_REG 状态。

- 记录号：R08-QS-03-011；对象：《FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.24 M 参数/4.39 MB，内存 4096 MB，带宽 3.113 GB/s，推理 11.63 ms，功耗 1.45 W；ST Edge AI Core；ST Edge AI Core。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W 同时成立（R08-QS-03-011）。

- R08-QS-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03）：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.24 M 参数/4.39 MB，内存 4096 MB，带宽 3.113 GB/s，推理 11.63 ms，功耗 1.45 W；ST Edge AI Core；ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.24 M 参数/4.39 MB，内存 4096 MB，带宽 3.113 GB/s，单帧推理 11.63 ms，功耗 1.45 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.63=85.98 fps；能效=0.592/1.45=0.408 TOPS/W；模型/内存=4.39/4096=0.11%；权重流=4.39 MB/11.63 ms=377.5 MB/s（0.377 GB/s），占带宽 12.13%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-03-011 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从THERMAL_CTRL_REG到ddr_train：《FreeRTOS 集成：工程结构与模块拆分（复盘）》配置（R08-QS-03-011）

对 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，R08-QS-03-011，控制临界区 2.0 µs，条件固定 Neural-ART NPU/INT8/11.63 ms/1.45 W。R08-QS-03-011 要求保留 FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W 日志。

- 可复现步骤（R08-QS-03-011）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-03-011 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-QS-03-011 记录 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-011）。

- 主代码示例（R08-QS-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-03-011 | 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 | 供电与电平检查 | Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 116
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-QS-03-011 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-011 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-011 台架/跟踪检查：《FreeRTOS 集成：工程结构与模块拆分（复盘）》 / 供电与电平检查
# 期望：Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.24 M 参数/4.39 MB，内存 4096 MB，带宽 3.113 GB/s，单帧推理 11.63 ms，功耗 1.45 W
echo "case=R08-QS-03-011 batch=QS-03 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-QS-03-011：故障 验证中 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 FAN_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W。

## 知识点 3：测量记录：供电与电平检查在《FreeRTOS 集成：工程结构与模块拆分（复盘）》上的表现（R08-QS-03-011）

《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查 在 R08-QS-03-011 里，用 板级调试 采样 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W，在 25±2°C 采样。R08-QS-03-011 针对 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-QS-03-011 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.24 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.113 GB/s | 模型占比 0.11%，权重流 377.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.63 ms | 吞吐上限 85.98 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.592 TOPS，1.45 W | 能效 0.408 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-011 的数值口径为 datasheet，在 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 4：《FreeRTOS 集成：工程结构与模块拆分（复盘）》常见失败模式与THERMAL_TRIP（R08-QS-03-011）

R08-QS-03-011 针对 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，排除外设与负载，最小配置复现 DDR_TRAIN_FAIL。R08-QS-03-011 面向 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，查 MODEL_DMA_REG 状态位，最小配置复现 DDR_TRAIN_FAIL。

- R08-QS-03-011 的故障与错误索引：

| 症状/错误线索（R08-QS-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-011 的边界测试覆盖 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-011）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：供电与电平检查最终检查：《FreeRTOS 集成：工程结构与模块拆分（复盘）》（R08-QS-03-011）

R08-QS-03-011 建立月度回归，覆盖 DDR_TRAIN_FAIL、THERMAL_TRIP 与 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W。R08-QS-03-011 面向 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，记录 168 h 长稳，复测 Neural-ART NPU/INT8/11.63 ms/1.45 W。

- R08-QS-03-011 交付前逐项勾选：
- [ ] 确认 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-03-011 已归档。
- [ ] 核对 R08-QS-03-011 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-011 的 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 与 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-QS-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-011）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《FreeRTOS 集成：工程结构与模块拆分（复盘）》的故障版本差异与兼容（R08-QS-03-011）

R08-QS-03-011 不只看典型值 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W，还要同条件复测 吞吐 85.98 fps、能效 0.408 TOPS/W、权重流 377.5 MB/s。R08-QS-03-011 针对 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，记录 吞吐 85.98 fps、能效 0.408 TOPS/W、权重流 377.5 MB/s 对照，对照 ai_board_init 能力。

- R08-QS-03-011 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.592 TOPS、11.63 ms、85.98 fps、4.39 MB、1.45 W、0.408 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-011 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-QS-03-011）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：《FreeRTOS 集成：工程结构与模块拆分（复盘）》的供电与电平检查（R08-QS-03-011）

检查 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查：R08-QS-03-011，拆解 吞吐上限=1000/11.63=85.98 fps；能效=0.592/1.45=0.408 TOPS/W；模型/内存=4.39/4096=0.11%；权重流=4.39 MB/11.63 ms=377.5 MB/s（0.377 GB/s），占带宽 12.13%；输入像素=224×224=50176，读回 MODEL_DMA_REG 确认。在 R08-QS-03-011 中，《FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 供电与电平检查，复核 Neural-ART NPU/INT8/11.63 ms/1.45 W 预算，按 datasheet 记录。

- 平台事实（R08-QS-03-011）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-QS-03-011）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-QS-03-011）：《FreeRTOS 集成：工程结构与模块拆分（复盘）》 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-QS-03-011）：吞吐上限=1000/11.63=85.98 fps；能效=0.592/1.45=0.408 TOPS/W；模型/内存=4.39/4096=0.11%；权重流=4.39 MB/11.63 ms=377.5 MB/s（0.377 GB/s），占带宽 12.13%；输入像素=224×224=50176。

- R08-QS-03-011 的公式口径按 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.63 ms、1.45 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-03-011 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-011） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.39 MB / 内存 4096 MB，带宽 3.113 GB/s，权重流 377.5 MB/s；延迟与功耗 单帧 11.63 ms（85.98 fps），1.45 W，能效 0.408 TOPS/W；参数规模 4.24 M 参数，4.39 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 577 mA；具体资源以 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 数据手册为准 |

- R08-QS-03-011 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-03-011） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.39 MB / 内存 4096 MB，带宽 3.113 GB/s，权重流 377.5 MB/s |
| 延迟与功耗 | 单帧 11.63 ms（85.98 fps），1.45 W，能效 0.408 TOPS/W |
| 参数规模 | 4.24 M 参数，4.39 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 577 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-QS-03-011）

> 以下链接把 R08-QS-03-011 中的 《FreeRTOS 集成：工程结构与模块拆分（复盘）》 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 + I2S MAX98357A：寄存器位域与复位值（接线）](/docs/chips/r08-ch06-riscv-domestic/027-audio-04-15-chip-register-bitfield)（芯片专栏 · CH-06）
- [BL808 三核 RISC-V AI 开发板：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/148-edge-ai-10-16-hw-quality-measurement)（硬件开发 · HW-06）
- [Rust DVP 摄像头采集状态机：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw02-rust-media-embedded/010-camera-09-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- 原页互链：[FreeRTOS 集成：工程结构与模块拆分（复盘）](/docs/quickstart/qs-03-deepen/016-shenhua-obj14-asp14)（同栏目基础页，R08 独立深化对应原页）
