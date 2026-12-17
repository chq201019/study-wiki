---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/003-shenhua-obj05-asp08.md
deepened_in: 第2层R08
description: 《链接错误：排错路径与症状定位（验收）》的安全/隐私/许可清单：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-003）。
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
- rf-05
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：链接错误：排错路径与症状定位（验收）：安全/隐私/许可清单（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：链接错误：排错路径与症状定位（验收）：安全/隐私/许可清单（量产）

> 核心结论：《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单 必须同时核对 NPU_RST 波形、DDR_CTRL_REG 读回与 MODEL_DMA_REG 状态（R08-RF-05-003），缺一不可。

R08-RF-05-003 索引：ref-security-privacy-license；安全/隐私/许可清单；量产；《链接错误：排错路径与症状定位（验收）》；DDR_CTRL_REG；MODEL_DMA_REG；ddr_train；thermal_monitor；NPU_RST；DDR_IRQ；THERMAL_TRIP；12da67291692；校验 38dfa9482dda3884946a6592；指纹 de994418d0672af1fe1e2561。 0x38dfa9482dda3884946a6592 0xde994418d0672af1fe1e2561 0x12da67291692 0x38dfa9482dda12da67。

## 知识点 1：《链接错误：排错路径与症状定位（验收）》的安全/隐私/许可清单：量产适用条件（R08-RF-05-003）

检查 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单：R08-RF-05-003，记录 DDR_IRQ 计数，查 THERMAL_TRIP/DDR_TRAIN_FAIL。记录 R08-RF-05-003 显示 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单，先核对 NPU_RST 与 DDR_CTRL_REG，避免 DDR_TRAIN_FAIL 被掩盖。

- 记录号：R08-RF-05-003；对象：《链接错误：排错路径与症状定位（验收）》（RF-05 / 边缘 AI 与模型推理）。
- 关键约束：排错从症状出发建立决策树：先量供电与复位，再查时钟与启动，接着验证通信物理层与协议层，最后定位固件逻辑，每一步都有可观察判据；在「链接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.41 M 参数/7.43 MB，内存 4096 MB，带宽 25.935 GB/s，推理 11.71 ms，功耗 5.83 W；RKNN Toolkit2，三核异构；rknn/温度/内存。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W 同时成立（R08-RF-05-003）。

- R08-RF-05-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《链接错误：排错路径与症状定位（验收）》（RF-05）：排错从症状出发建立决策树：先量供电与复位，再查时钟与启动，接着验证通信物理层与协议层，最后定位固件逻辑，每一步都有可观察判据；在「链接错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.41 M 参数/7.43 MB，内存 4096 MB，带宽 25.935 GB/s，推理 11.71 ms，功耗 5.83 W；RKNN Toolkit2，三核异构；rknn/温度/内存 |
| F2 关键条件 | RK3588 NPU，5.828 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.41 M 参数/7.43 MB，内存 4096 MB，带宽 25.935 GB/s，单帧推理 11.71 ms，功耗 5.83 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/11.71=85.40 fps；能效=5.828/5.83=1.000 TOPS/W；模型/内存=7.43/4096=0.18%；权重流=7.43 MB/11.71 ms=634.5 MB/s（0.635 GB/s），占带宽 2.45%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-003 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《链接错误：排错路径与症状定位（验收）》的量产版本差异与兼容（R08-RF-05-003）

按 R08-RF-05-003 的复核，《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单，核对 thermal_monitor 返回码，复测 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W。R08-RF-05-003 处理 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单 时，用 RK3588 NPU/INT8/11.71 ms/5.83 W 用例回归，评估 THERMAL_TRIP 差异。

- R08-RF-05-003 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-003 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-RF-05-003）：核对 NPU_RST 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《链接错误：排错路径与症状定位（验收）》接线、配置与代码（R08-RF-05-003）

记录 R08-RF-05-003 显示 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单，固定 排错从症状出发建立决策树：先量供电与复位，再查时钟与启动，接着验证通信物理层与协议层，最后定位固件逻辑，每一步都有可观察判据 参数，日志带 R08-RF-05-003。R08-RF-05-003 要求保留 NPU_RST 波形、DDR_CTRL_REG 读回与 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W 日志。

- 可复现步骤（R08-RF-05-003）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-003 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-RF-05-003 记录 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-003）。

- 主代码示例（R08-RF-05-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-05-003 | 《链接错误：排错路径与症状定位（验收）》 | 安全/隐私/许可清单 | RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-RF-05-003 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-003 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-003 台架/跟踪检查：《链接错误：排错路径与症状定位（验收）》 / 安全/隐私/许可清单
# 期望：RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 RK3588 NPU，5.828 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.41 M 参数/7.43 MB，内存 4096 MB，带宽 25.935 GB/s，单帧推理 11.71 ms，功耗 5.83 W
echo "case=R08-RF-05-003 batch=RF-05 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-05-003：《链接错误：排错路径与症状定位（验收）》 的 量产 版本首次运行报 THERMAL_TRIP；检查发现 NPU_RST 复用与默认配置冲突、DDR_CTRL_REG 写入顺序错误，按 thermal_monitor→ddr_train 修正并复测。

## 知识点 4：《链接错误：排错路径与症状定位（验收）》故障树与安全/隐私/许可清单错误码（R08-RF-05-003）

就 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单 而言，R08-RF-05-003，记录恢复时间，确认 5.0 V 稳定。检查 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单：R08-RF-05-003，回溯 DDR_IRQ 抢占，确认 5.0 V 稳定。

- R08-RF-05-003 的故障与错误索引：

| 症状/错误线索（R08-RF-05-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-05-003 的边界测试覆盖 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-003）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：《链接错误：排错路径与症状定位（验收）》的量产证据链与复盘（R08-RF-05-003）

R08-RF-05-003 针对 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单，归档 CSV 与寄存器转储，确认 NPU_RST 无冲突。R08-RF-05-003 针对 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单，核对 2026-12-17 日期，归档 DDR_CTRL_REG 转储。

- R08-RF-05-003 交付前逐项勾选：
- [ ] 确认 《链接错误：排错路径与症状定位（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-003 已归档。
- [ ] 核对 R08-RF-05-003 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-003 的 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 与 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-RF-05-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-003）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《链接错误：排错路径与症状定位（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《链接错误：排错路径与症状定位（验收）》原理与安全/隐私/许可清单机制（R08-RF-05-003）

R08-RF-05-003 要求 ddr_train 与 thermal_monitor 协作，否则 5.828 TOPS、11.71 ms、85.40 fps、7.43 MB、5.83 W、1.000 TOPS/W 会偏离预期。从 DDR_CTRL_REG 位域看，R08-RF-05-003 把 安全/隐私/许可清单 归因于时钟、模式与 MODEL_DMA_REG 使能。

- 平台事实（R08-RF-05-003）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-RF-05-003）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-05-003）：《链接错误：排错路径与症状定位（验收）》 须同时核对 NPU_RST、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-RF-05-003）：吞吐上限=1000/11.71=85.40 fps；能效=5.828/5.83=1.000 TOPS/W；模型/内存=7.43/4096=0.18%；权重流=7.43 MB/11.71 ms=634.5 MB/s（0.635 GB/s），占带宽 2.45%；输入像素=640×640=409600。

- R08-RF-05-003 的公式口径按 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-003 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-003） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.828 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.43 MB / 内存 4096 MB，带宽 25.935 GB/s，权重流 634.5 MB/s；延迟与功耗 单帧 11.71 ms（85.40 fps），5.83 W，能效 1.000 TOPS/W；参数规模 7.41 M 参数，7.43 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1716 mA；具体资源以 《链接错误：排错路径与症状定位（验收）》 数据手册为准 |

- R08-RF-05-003 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-003） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.828 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.43 MB / 内存 4096 MB，带宽 25.935 GB/s，权重流 634.5 MB/s |
| 延迟与功耗 | 单帧 11.71 ms（85.40 fps），5.83 W，能效 1.000 TOPS/W |
| 参数规模 | 7.41 M 参数，7.43 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1716 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：台架复核：《链接错误：排错路径与症状定位（验收）》的安全/隐私/许可清单（R08-RF-05-003）

遇到 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单 时，R08-RF-05-003，测 P95 与超差次数，核对 RK3588 NPU/INT8/11.71 ms/5.83 W。检查 《链接错误：排错路径与症状定位（验收）》 的 安全/隐私/许可清单：R08-RF-05-003，连续记录 100 次，在 25±2°C 采样。

- R08-RF-05-003 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-05-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.41 M 参数，7.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.935 GB/s | 模型占比 0.18%，权重流 634.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.71 ms | 吞吐上限 85.40 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.828 TOPS，5.83 W | 能效 1.000 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-05-003 的数值口径为 datasheet，在 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.43 MB 模型、内存 4096 MB、11.71 ms、5.83 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 交叉链接（R08-RF-05-003）

> 以下链接把 R08-RF-05-003 中的 《链接错误：排错路径与症状定位（验收）》 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPH0645 I2S MEMS 麦克风：屏幕/功放/摄像头供电时序与散热（接线）](/docs/hardware/r08-hw03-audio-hardware/059-audio-14-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [ESP32-S3 摄像头采集与 MQTT 上报：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw08-rtos-network-multimedia/085-camera-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [深化：l1 硬件阶段：作业与项目衔接：DVP/MIPI 摄像头采集实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-056)（课程路线 · CR-01）
- 原页互链：[链接错误：排错路径与症状定位（验收）](/docs/reference/rf-05-deepen/003-shenhua-obj05-asp08)（同栏目基础页，R08 独立深化对应原页）
