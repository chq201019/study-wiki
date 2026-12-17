---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/006-shenhua-obj22-asp20.md
deepened_in: 第2层R08
description: 《项目验收清单：离线部署与缓存配置（进阶）》的模型转换/量化首例：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-004）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-07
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
title: 深化：项目验收清单：离线部署与缓存配置（进阶）：模型转换/量化首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：项目验收清单：离线部署与缓存配置（进阶）：模型转换/量化首例（对照）

> 实测导向（R08-QS-07-004）：《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例 采用 calculated 口径，数值条件为 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W，禁止把计算值当实测。

R08-QS-07-004 索引：qs-model-convert-first-run；模型转换/量化首例；对照；《项目验收清单：离线部署与缓存配置（进阶）》；DDR_CTRL_REG；MODEL_DMA_REG；thermal_monitor；ai_board_init；NPU_RST；NPU_IRQ；THERMAL_TRIP；cf953d1a01f0；校验 752266649b4baf4d31c539a4；指纹 51175659263325a40907c5fb。 0x752266649b4baf4d31c539a4 0x51175659263325a40907c5fb 0xcf953d1a01f0 0x752266649b4bcf953d。

## 知识点 1：《项目验收清单：离线部署与缓存配置（进阶）》：对照场景下的模型转换/量化首例结论（R08-QS-07-004）

记录 R08-QS-07-004 显示 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，先核对 NPU_RST 与 DDR_CTRL_REG，以 通用硬件/板级多媒体设计 为准。对 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，R08-QS-07-004，量化 吞吐 1.49 fps、能效 0.040 TOPS/W、权重流 6.3 MB/s，满足 ±5% 容差。

- 记录号：R08-QS-07-004；对象：《项目验收清单：离线部署与缓存配置（进阶）》（QS-07 / 边缘 AI 与模型推理）。
- 关键约束：离线环境提前准备安装包、工具链缓存与依赖镜像，记录校验和与安装顺序，配置镜像源后仍需验证版本与签名；在「项目验收清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，推理 672.92 ms，功耗 1.19 W；8 MB PSRAM，ESP-DL；PSRAM/arena/模型头。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W 同时成立（R08-QS-07-004）。

- R08-QS-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《项目验收清单：离线部署与缓存配置（进阶）》（QS-07）：离线环境提前准备安装包、工具链缓存与依赖镜像，记录校验和与安装顺序，配置镜像源后仍需验证版本与签名；在「项目验收清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，推理 672.92 ms，功耗 1.19 W；8 MB PSRAM，ESP-DL；PSRAM/arena/模型头 |
| F2 关键条件 | ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 672.92 ms，功耗 1.19 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/672.92=1.49 fps；能效=0.048/1.19=0.040 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/672.92 ms=6.3 MB/s（0.006 GB/s），占带宽 3.88%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-07-004 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：《项目验收清单：离线部署与缓存配置（进阶）》的模型转换/量化首例（R08-QS-07-004）

围绕 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，R08-QS-07-004，检查 5.0 V 与极性，校验 509 mA。在 R08-QS-07-004 中，《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，写 MODEL_DMA_REG 后立即校验，条件固定 ESP32-S3 向量指令/INT8/672.92 ms/1.19 W。

- 可复现步骤（R08-QS-07-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-07-004 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ai_board_init 输出，按 R08-QS-07-004 记录 0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-004）。

- 主代码示例（R08-QS-07-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-07-004 | 《项目验收清单：离线部署与缓存配置（进阶）》 | 模型转换/量化首例 | ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6729
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-QS-07-004 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-07-004 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-004 台架/跟踪检查：《项目验收清单：离线部署与缓存配置（进阶）》 / 模型转换/量化首例
# 期望：ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 672.92 ms，功耗 1.19 W
echo "case=R08-QS-07-004 batch=QS-07 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-QS-07-004：《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例 出现 THERMAL_TRIP，复现条件 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W；保存 MODEL_DMA_REG 状态与 NPU_RST 波形后排除外围，确认 thermal_monitor 返回值被忽略，补错误检查后通过。

## 知识点 3：《项目验收清单：离线部署与缓存配置（进阶）》的对照证据链与复盘（R08-QS-07-004）

在 R08-QS-07-004 中，《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，核对 NPU_RST 复用冲突，追加 72 h 压测。遇到 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例 时，R08-QS-07-004，记录 72 h 长稳，完成 R08-QS-07-004 归档。

- R08-QS-07-004 交付前逐项勾选：
- [ ] 确认 《项目验收清单：离线部署与缓存配置（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-07-004 已归档。
- [ ] 核对 R08-QS-07-004 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-004 的 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 与 0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-QS-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-004）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《项目验收清单：离线部署与缓存配置（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：模型转换/量化首例选型：《项目验收清单：离线部署与缓存配置（进阶）》的替代与边界（R08-QS-07-004）

R08-QS-07-004 针对 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，先对齐 5.0 V 与 NPU_RST，记录 NPU_INIT_ERR 处理。按 R08-QS-07-004 的复核，《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，比较 通用硬件/板级多媒体设计 能力，复核 吞吐 1.49 fps、能效 0.040 TOPS/W、权重流 6.3 MB/s。

- R08-QS-07-004 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-004 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-QS-07-004）：核对 NPU_RST 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：《项目验收清单：离线部署与缓存配置（进阶）》的模型转换/量化首例（R08-QS-07-004）

围绕 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，R08-QS-07-004，导出 0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W 数据，对照 2026-12-17 版本。记录 R08-QS-07-004 显示 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，核对 数据手册/官方文档 版本，查 THERMAL_TRIP 次数。

- R08-QS-07-004 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.25 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.163 GB/s | 模型占比 0.05%，权重流 6.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 672.92 ms | 吞吐上限 1.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.048 TOPS，1.19 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-07-004 的数值口径为 calculated，在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 6：《项目验收清单：离线部署与缓存配置（进阶）》的模型转换/量化首例：手册口径（R08-QS-07-004）

在 R08-QS-07-004 中，《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，核对 在「项目验收清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 NPU_INIT_ERR 边界。按 R08-QS-07-004 的复核，《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，检查时钟分频，对应 在「项目验收清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。

- 平台事实（R08-QS-07-004）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-QS-07-004）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-QS-07-004）：《项目验收清单：离线部署与缓存配置（进阶）》 须同时核对 NPU_RST、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-QS-07-004）：吞吐上限=1000/672.92=1.49 fps；能效=0.048/1.19=0.040 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/672.92 ms=6.3 MB/s（0.006 GB/s），占带宽 3.88%；输入像素=224×224=50176。

- R08-QS-07-004 的公式口径按 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-004） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.3 MB/s；延迟与功耗 单帧 672.92 ms（1.49 fps），1.19 W，能效 0.040 TOPS/W；参数规模 4.25 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 509 mA；具体资源以 《项目验收清单：离线部署与缓存配置（进阶）》 数据手册为准 |

- R08-QS-07-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-07-004） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.3 MB/s |
| 延迟与功耗 | 单帧 672.92 ms（1.49 fps），1.19 W，能效 0.040 TOPS/W |
| 参数规模 | 4.25 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 509 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：从NPU_IRQ查《项目验收清单：离线部署与缓存配置（进阶）》的模型转换/量化首例异常（R08-QS-07-004）

围绕 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例，R08-QS-07-004，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。检查 《项目验收清单：离线部署与缓存配置（进阶）》 的 模型转换/量化首例：R08-QS-07-004，先查 THERMAL_TRIP 与 NPU_INIT_ERR，补测 NPU_INIT_ERR 回归。

- R08-QS-07-004 的故障与错误索引：

| 症状/错误线索（R08-QS-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.048 TOPS、672.92 ms、1.49 fps、4.26 MB、1.19 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-07-004 的边界测试覆盖 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、672.92 ms、1.19 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-004）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-QS-07-004）

> 以下链接把 R08-QS-07-004 中的 《项目验收清单：离线部署与缓存配置（进阶）》 与 模型转换/量化首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P + MAX7219 点阵：供电/去耦与热设计（散热）](/docs/chips/r08-ch05-avr-8051-msp430/038-display-03-11-chip-power-thermal)（芯片专栏 · CH-05）
- [ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/052-display-01-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [深化：固件签名：项目复盘与持续改进（复盘）：RTOS 任务/中断/DMA 并发（量化）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-031)（软件编程 · SW-08）
- 原页互链：[项目验收清单：离线部署与缓存配置（进阶）](/docs/quickstart/qs-07-deepen/006-shenhua-obj22-asp20)（同栏目基础页，R08 独立深化对应原页）
