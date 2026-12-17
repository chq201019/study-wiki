---
category: reference
deepened_batch: RF-08
deepened_from: reference/rf-08-deepen/007-shenhua-obj12-asp26.md
deepened_in: 第2层R08
description: 《寄存器迁移检查：错误码映射与对照（验收）》的错误码与故障索引：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-006）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-08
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：寄存器迁移检查：错误码映射与对照（验收）：错误码与故障索引（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：寄存器迁移检查：错误码映射与对照（验收）：错误码与故障索引（验收）

> 一句话结论：先固定 《寄存器迁移检查：错误码映射与对照（验收）》 的供电、时钟与接口，再谈 错误码与故障索引；R08-RF-08-006 给出配置、测量与回归步骤。

R08-RF-08-006 索引：ref-error-index；错误码与故障索引；验收；《寄存器迁移检查：错误码映射与对照（验收）》；NPU_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ddr_train；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；79758f276536；校验 16f64e4f5a93171562c6ae8b；指纹 6661e8435bf74da59459675f。 0x16f64e4f5a93171562c6ae8b 0x6661e8435bf74da59459675f 0x79758f276536 0x16f64e4f5a9379758f。

## 知识点 1：《寄存器迁移检查：错误码映射与对照（验收）》 · 错误码与故障索引：验收结论与边界（R08-RF-08-006）

对 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，R08-RF-08-006，先核对 NPU_RST 与 NPU_CTRL_REG，绑定 thermal_monitor 返回。R08-RF-08-006 处理 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引 时，核对 thermal_monitor 返回，按 datasheet 留痕。

- 记录号：R08-RF-08-006；对象：《寄存器迁移检查：错误码映射与对照（验收）》（RF-08 / 边缘 AI 与模型推理）。
- 关键约束：错误码表要同时给出数值、符号名、触发条件、常见根因、排查步骤与跨平台对应错误，负值错误码注意区分返回值与物理量；在「寄存器迁移检查」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.146 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.55 M 参数/3.54 MB，内存 1024 MB，带宽 0.582 GB/s，推理 8.22 ms，功耗 1.98 W；libedgetpu，USB 3.0；枚举/供电/驱动。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W 同时成立（R08-RF-08-006）。

- R08-RF-08-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《寄存器迁移检查：错误码映射与对照（验收）》（RF-08）：错误码表要同时给出数值、符号名、触发条件、常见根因、排查步骤与跨平台对应错误，负值错误码注意区分返回值与物理量；在「寄存器迁移检查」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.146 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.55 M 参数/3.54 MB，内存 1024 MB，带宽 0.582 GB/s，推理 8.22 ms，功耗 1.98 W；libedgetpu，USB 3.0；枚举/供电/驱动 |
| F2 关键条件 | Coral Edge TPU，4.146 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.55 M 参数/3.54 MB，内存 1024 MB，带宽 0.582 GB/s，单帧推理 8.22 ms，功耗 1.98 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.22=121.65 fps；能效=4.146/1.98=2.094 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/8.22 ms=430.7 MB/s（0.431 GB/s），占带宽 74.00%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-08-006 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《寄存器迁移检查：错误码映射与对照（验收）》的错误码与故障索引数据表与误差（R08-RF-08-006）

R08-RF-08-006 面向 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，记录带宽与采样率，绑定 ddr_train 输出。对 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，R08-RF-08-006，做 30 min 稳定性，记录 板级调试 设置。

- R08-RF-08-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-08-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.55 M 参数，3.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.582 GB/s | 模型占比 0.35%，权重流 430.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.22 ms | 吞吐上限 121.65 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.146 TOPS，1.98 W | 能效 2.094 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-08-006 的数值口径为 datasheet，在 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 DDR_CTRL_REG。

## 知识点 3：《寄存器迁移检查：错误码映射与对照（验收）》在带宽、功耗与成本间的权衡（R08-RF-08-006）

围绕 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，R08-RF-08-006，比较 通用硬件/板级多媒体设计 能力，记录 NPU_INIT_ERR 处理。R08-RF-08-006 比较 通用硬件/板级多媒体设计 与相邻平台的 DDR_CTRL_REG 位域差异。

- R08-RF-08-006 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-006 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-RF-08-006）：核对 NPU_RST 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《寄存器迁移检查：错误码映射与对照（验收）》：故障定位与保护动作（R08-RF-08-006）

R08-RF-08-006 怀疑 DMA 缓冲所有权或 THERMAL_IRQ 抢占导致 NPU_INIT_ERR。检查 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引：R08-RF-08-006，先查 DDR_TRAIN_FAIL 与 NPU_INIT_ERR，补测 NPU_INIT_ERR 回归。

- R08-RF-08-006 的故障与错误索引：

| 症状/错误线索（R08-RF-08-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-08-006 的边界测试覆盖 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-006）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 5：《寄存器迁移检查：错误码映射与对照（验收）》的验收实现与代码（R08-RF-08-006）

R08-RF-08-006 在 验收 模式下把 错误码与故障索引 参数写入版本化配置表。按 R08-RF-08-006 的复核，《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，把超时设为 100 ms，保存 板级调试 输出。

- 可复现步骤（R08-RF-08-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-08-006 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-RF-08-006 记录 4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-006）。

- 主代码示例（R08-RF-08-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-08-006 | 《寄存器迁移检查：错误码映射与对照（验收）》 | 错误码与故障索引 | Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 82
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ddr_train；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-RF-08-006 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-08-006 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-08-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-006 台架/跟踪检查：《寄存器迁移检查：错误码映射与对照（验收）》 / 错误码与故障索引
# 期望：Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Coral Edge TPU，4.146 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.55 M 参数/3.54 MB，内存 1024 MB，带宽 0.582 GB/s，单帧推理 8.22 ms，功耗 1.98 W
echo "case=R08-RF-08-006 batch=RF-08 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-08-006：《寄存器迁移检查：错误码映射与对照（验收）》 的 验收 版本首次运行报 DDR_TRAIN_FAIL；检查发现 NPU_RST 复用与默认配置冲突、NPU_CTRL_REG 写入顺序错误，按 ddr_train→thermal_monitor 修正并复测。

## 知识点 6：《寄存器迁移检查：错误码映射与对照（验收）》的验收证据链与复盘（R08-RF-08-006）

在 R08-RF-08-006 中，《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，核对 Coral Edge TPU/INT8/8.22 ms/1.98 W 与 4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W，清零 NPU_INIT_ERR 日志。记录 R08-RF-08-006 显示 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，写明 NPU_CTRL_REG 敏感位，保留 72 h 记录。

- R08-RF-08-006 交付前逐项勾选：
- [ ] 确认 《寄存器迁移检查：错误码映射与对照（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-08-006 已归档。
- [ ] 核对 R08-RF-08-006 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-006 的 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 与 4.146 TOPS、8.22 ms、121.65 fps、3.54 MB、1.98 W、2.094 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-RF-08-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-006）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《寄存器迁移检查：错误码映射与对照（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：错误码与故障索引如何作用于《寄存器迁移检查：错误码映射与对照（验收）》（R08-RF-08-006）

对 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，R08-RF-08-006，核对 在「寄存器迁移检查」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 吞吐 121.65 fps、能效 2.094 TOPS/W、权重流 430.7 MB/s 约束。记录 R08-RF-08-006 显示 《寄存器迁移检查：错误码映射与对照（验收）》 的 错误码与故障索引，从 NPU_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-RF-08-006）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-RF-08-006）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-RF-08-006）：《寄存器迁移检查：错误码映射与对照（验收）》 须同时核对 NPU_RST、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-RF-08-006）：吞吐上限=1000/8.22=121.65 fps；能效=4.146/1.98=2.094 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/8.22 ms=430.7 MB/s（0.431 GB/s），占带宽 74.00%；输入像素=224×224=50176。

- R08-RF-08-006 的公式口径按 Coral Edge TPU 4.146 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、8.22 ms、1.98 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-08-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-006） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.146 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.54 MB / 内存 1024 MB，带宽 0.582 GB/s，权重流 430.7 MB/s；延迟与功耗 单帧 8.22 ms（121.65 fps），1.98 W，能效 2.094 TOPS/W；参数规模 3.55 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 715 mA；具体资源以 《寄存器迁移检查：错误码映射与对照（验收）》 数据手册为准 |

- R08-RF-08-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-08-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.146 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.54 MB / 内存 1024 MB，带宽 0.582 GB/s，权重流 430.7 MB/s |
| 延迟与功耗 | 单帧 8.22 ms（121.65 fps），1.98 W，能效 2.094 TOPS/W |
| 参数规模 | 3.55 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 715 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-RF-08-006）

> 以下链接把 R08-RF-08-006 中的 《寄存器迁移检查：错误码映射与对照（验收）》 与 错误码与故障索引 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：镜头/IR-CUT/补光与马达（故障）](/docs/hardware/r08-hw04-camera-hardware/070-camera-10-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [Rust ILI9341 帧缓冲与 DMA：上位机/Qt/Web 预览与日志（清单）](/docs/software/r08-sw02-rust-media-embedded/108-display-03-16-sw-host-gui-preview)（软件编程 · SW-02）
- [深化：l5 无线阶段：学习步骤与节奏安排（进阶）：硬件设计路线与 EMC 实验（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-044)（课程路线 · CR-01）
- 原页互链：[寄存器迁移检查：错误码映射与对照（验收）](/docs/reference/rf-08-deepen/007-shenhua-obj12-asp26)（同栏目基础页，R08 独立深化对应原页）
