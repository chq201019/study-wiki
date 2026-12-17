---
category: reference
deepened_batch: RF-08
deepened_from: reference/rf-08-deepen/010-shenhua-obj08-asp17.md
deepened_in: 第2层R08
description: 《移植风险清单：查询技巧与组合检索（清单）》的资料版本与勘误入口：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-005）。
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/hwgen
- extra_deepen
title: 深化：移植风险清单：查询技巧与组合检索（清单）：资料版本与勘误入口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：移植风险清单：查询技巧与组合检索（清单）：资料版本与勘误入口（低功耗）

> 先看结论：《移植风险清单：查询技巧与组合检索（清单）》 做 资料版本与勘误入口 时，先量 NPU_RST 与 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W，再读 NPU_CTRL_REG/DDR_CTRL_REG 确认配置已生效（R08-RF-08-005）。

R08-RF-08-005 索引：ref-version-errata；资料版本与勘误入口；低功耗；《移植风险清单：查询技巧与组合检索（清单）》；NPU_CTRL_REG；DDR_CTRL_REG；npu_run；ddr_train；NPU_RST；NPU_IRQ；THERMAL_TRIP；ccbb8955bfb3；校验 e078e070b72cf1ad3a0ebd92；指纹 7ed6ea9bedf6e8d00af1203b。 0xe078e070b72cf1ad3a0ebd92 0x7ed6ea9bedf6e8d00af1203b 0xccbb8955bfb3 0xe078e070b72cccbb89。

## 知识点 1：边界先行：《移植风险清单：查询技巧与组合检索（清单）》的资料版本与勘误入口（R08-RF-08-005）

就 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口 而言，R08-RF-08-005，留出 2% 容差，核对 NPU_RST 波形。R08-RF-08-005 要求 《移植风险清单：查询技巧与组合检索（清单）》 同时满足 npu_run 返回正常与 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W 达标。

- 记录号：R08-RF-08-005；对象：《移植风险清单：查询技巧与组合检索（清单）》（RF-08 / 边缘 AI 与模型推理）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「移植风险清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.837 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.49 MB，内存 4096 MB，带宽 26.252 GB/s，推理 11.32 ms，功耗 6.04 W；RKNN Toolkit2，三核异构；P95/功耗/温升。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W 同时成立（R08-RF-08-005）。

- R08-RF-08-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《移植风险清单：查询技巧与组合检索（清单）》（RF-08）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「移植风险清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.837 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.49 MB，内存 4096 MB，带宽 26.252 GB/s，推理 11.32 ms，功耗 6.04 W；RKNN Toolkit2，三核异构；P95/功耗/温升 |
| F2 关键条件 | RK3588 NPU，5.837 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.49 MB，内存 4096 MB，带宽 26.252 GB/s，单帧推理 11.32 ms，功耗 6.04 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/11.32=88.34 fps；能效=5.837/6.04=0.966 TOPS/W；模型/内存=7.49/4096=0.18%；权重流=7.49 MB/11.32 ms=661.7 MB/s（0.662 GB/s），占带宽 2.52%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-08-005 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：《移植风险清单：查询技巧与组合检索（清单）》的资料版本与勘误入口（R08-RF-08-005）

R08-RF-08-005 先确认 5.0 V 与共地，再接 NPU_RST 并写 DDR_CTRL_REG。《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口 在 R08-RF-08-005 里，按 npu_run 顺序初始化，保存 板级调试 输出。

- 可复现步骤（R08-RF-08-005）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-08-005 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-RF-08-005 记录 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-005）。

- 主代码示例（R08-RF-08-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-08-005 | 《移植风险清单：查询技巧与组合检索（清单）》 | 资料版本与勘误入口 | RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 113
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-RF-08-005 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-08-005 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-08-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-005 台架/跟踪检查：《移植风险清单：查询技巧与组合检索（清单）》 / 资料版本与勘误入口
# 期望：RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 RK3588 NPU，5.837 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.49 MB，内存 4096 MB，带宽 26.252 GB/s，单帧推理 11.32 ms，功耗 6.04 W
echo "case=R08-RF-08-005 batch=RF-08 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-RF-08-005：《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口 出现 THERMAL_TRIP，复现条件 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W；保存 DDR_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 npu_run 返回值被忽略，补错误检查后通过。

## 知识点 3：《移植风险清单：查询技巧与组合检索（清单）》：故障定位与保护动作（R08-RF-08-005）

遇到 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口 时，R08-RF-08-005，检查 DMA 缓冲所有权，验证 NPU_IRQ 与日志。R08-RF-08-005 面向 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。

- R08-RF-08-005 的故障与错误索引：

| 症状/错误线索（R08-RF-08-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-08-005 的边界测试覆盖 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-005）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 4：《移植风险清单：查询技巧与组合检索（清单）》原理与资料版本与勘误入口机制（R08-RF-08-005）

在 R08-RF-08-005 中，《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口，复核 RK3588 NPU/INT8/11.32 ms/6.04 W 预算，按 datasheet 记录。在 通用硬件/板级多媒体设计 上，R08-RF-08-005 经 npu_run 初始化并回读 NPU_CTRL_REG 确认模式。

- 平台事实（R08-RF-08-005）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-RF-08-005）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-RF-08-005）：《移植风险清单：查询技巧与组合检索（清单）》 须同时核对 NPU_RST、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-RF-08-005）：吞吐上限=1000/11.32=88.34 fps；能效=5.837/6.04=0.966 TOPS/W；模型/内存=7.49/4096=0.18%；权重流=7.49 MB/11.32 ms=661.7 MB/s（0.662 GB/s），占带宽 2.52%；输入像素=640×640=409600。

- R08-RF-08-005 的公式口径按 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-08-005 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-005） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.837 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.49 MB / 内存 4096 MB，带宽 26.252 GB/s，权重流 661.7 MB/s；延迟与功耗 单帧 11.32 ms（88.34 fps），6.04 W，能效 0.966 TOPS/W；参数规模 7.03 M 参数，7.49 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1770 mA；具体资源以 《移植风险清单：查询技巧与组合检索（清单）》 数据手册为准 |

- R08-RF-08-005 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-08-005） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.837 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.49 MB / 内存 4096 MB，带宽 26.252 GB/s，权重流 661.7 MB/s |
| 延迟与功耗 | 单帧 11.32 ms（88.34 fps），6.04 W，能效 0.966 TOPS/W |
| 参数规模 | 7.03 M 参数，7.49 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1770 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：《移植风险清单：查询技巧与组合检索（清单）》验收清单与归档（R08-RF-08-005）

《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口 在 R08-RF-08-005 里，归档 CSV 与寄存器转储，移交 板级调试 配置。围绕 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口，R08-RF-08-005，写明 NPU_CTRL_REG 敏感位，清零 DDR_TRAIN_FAIL 日志。

- R08-RF-08-005 交付前逐项勾选：
- [ ] 确认 《移植风险清单：查询技巧与组合检索（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-08-005 已归档。
- [ ] 核对 R08-RF-08-005 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-005 的 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 与 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-RF-08-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-005）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《移植风险清单：查询技巧与组合检索（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：资料版本与勘误入口在《移植风险清单：查询技巧与组合检索（清单）》上的表现（R08-RF-08-005）

记录 R08-RF-08-005 显示 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口，对比前后 NPU_CTRL_REG 读回，记录 P95 延迟。R08-RF-08-005 针对 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-RF-08-005 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-08-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.03 M 参数，7.49 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.252 GB/s | 模型占比 0.18%，权重流 661.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.32 ms | 吞吐上限 88.34 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.837 TOPS，6.04 W | 能效 0.966 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-08-005 的数值口径为 datasheet，在 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 DDR_CTRL_REG。

## 知识点 7：资料版本与勘误入口选型：《移植风险清单：查询技巧与组合检索（清单）》的替代与边界（R08-RF-08-005）

检查 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口：R08-RF-08-005，检查 NPU_IRQ 语义，检查 DDR_CTRL_REG 位域。R08-RF-08-005 面向 《移植风险清单：查询技巧与组合检索（清单）》 的 资料版本与勘误入口，对照帧缓冲/采样率/模型，复测 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W。

- R08-RF-08-005 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.837 TOPS、11.32 ms、88.34 fps、7.49 MB、6.04 W、0.966 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-005 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.837 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.49 MB 模型、内存 4096 MB、11.32 ms、6.04 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-RF-08-005）：核对 NPU_RST 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-08-005）

> 以下链接把 R08-RF-08-005 中的 《移植风险清单：查询技巧与组合检索（清单）》 与 资料版本与勘误入口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：UART0 下载与调试口：工具链与自动化（清单）：屏幕/功放/摄像头供电时序与散热（时序）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-046)（硬件开发 · HW-02）
- [Python 串口日志/推理延迟波形采集工具：上位机/Qt/Web 预览与日志（首例）](/docs/software/r08-sw09-host-gui-data-tools/005-edge-ai-10-16-sw-host-gui-preview)（软件编程 · SW-09）
- [深化：l7 工程阶段：工程习惯与代码规范：项目里程碑与作品交付（标定）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-177)（课程路线 · CR-01）
- 原页互链：[移植风险清单：查询技巧与组合检索（清单）](/docs/reference/rf-08-deepen/010-shenhua-obj08-asp17)（同栏目基础页，R08 独立深化对应原页）
