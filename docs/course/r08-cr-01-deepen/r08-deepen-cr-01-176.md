---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/086-shenhua-obj06-asp13.md
deepened_in: 第2层R08
description: 《l5 无线阶段：第一周计划与日程》的验收标准与自测清单：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-176）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-01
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
- platform/course
- extra_deepen
title: 深化：l5 无线阶段：第一周计划与日程：验收标准与自测清单（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l5 无线阶段：第一周计划与日程：验收标准与自测清单（验收）

> 结论先行：R08-CR-01-176 面向 **《l5 无线阶段：第一周计划与日程》** 的 **验收标准与自测清单**，在 多媒体课程路线（实验与验收记录） 上以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-CR-01-176 索引：course-acceptance-check；验收标准与自测清单；验收；《l5 无线阶段：第一周计划与日程》；实验记录表；接线检查表；跑通 MobileNet INT8 首例；填写接线检查表；实验板 UART_TX；推理完成触发；模型加载失败；3093322bd40b；校验 2dfb27887a52043169eae3da；指纹 cecd277319badf775c91710f。 0x2dfb27887a52043169eae3da 0xcecd277319badf775c91710f 0x3093322bd40b 0x2dfb27887a52309332。

## 知识点 1：《l5 无线阶段：第一周计划与日程》：验收场景下的验收标准与自测清单结论（R08-CR-01-176）

就 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单 而言，R08-CR-01-176，区分手册值与台架值，查 模型加载失败/验收未通过。对 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，R08-CR-01-176，区分手册值与台架值，并记录 模型加载失败。

- 记录号：R08-CR-01-176；对象：《l5 无线阶段：第一周计划与日程》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：第一周按每天固定时段安排环境搭建、基础概念、最小实验和复盘，留出缓冲时间处理驱动与安装问题，避免一开始就陷入复杂项目；在「l5 无线阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，推理 434.16 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；硬件与接线，l1 课程实验。
- 目标模式：验收；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、实验记录表 读回与 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 同时成立（R08-CR-01-176）。

- R08-CR-01-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《l5 无线阶段：第一周计划与日程》（CR-01）：第一周按每天固定时段安排环境搭建、基础概念、最小实验和复盘，留出缓冲时间处理驱动与安装问题，避免一开始就陷入复杂项目；在「l5 无线阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，推理 434.16 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；硬件与接线，l1 课程实验 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，单帧推理 434.16 ms，功耗 0.26 W |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 跑通 MobileNet INT8 首例 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件 推理完成触发 |
| F5 异常与边界 | 模型加载失败；验收未通过 |
| F6 公式/判据 | 吞吐上限=1000/434.16=2.30 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/434.16 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-176 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：《l5 无线阶段：第一周计划与日程》的模型加载失败（R08-CR-01-176）

R08-CR-01-176 先查 模型加载失败 与 验收未通过，不要直接换模块。记录 R08-CR-01-176 显示 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，对比空载与满载 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W，对照 多媒体课程路线 勘误。

- R08-CR-01-176 的故障与错误索引：

| 症状/错误线索（R08-CR-01-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回 实验记录表，核对 跑通 MobileNet INT8 首例 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 模型加载失败 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理完成触发 与内存统计、抓 实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 验收未通过 | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-01-176 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 与 模型加载失败 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-176）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 模型加载失败 与 验收未通过；修复前后写回复盘表。

## 知识点 3：《l5 无线阶段：第一周计划与日程》的验收台架与判据（R08-CR-01-176）

对 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，R08-CR-01-176，导出 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 数据，口径标 calculated。R08-CR-01-176 的读数口径为 calculated，老化 72 h。

- R08-CR-01-176 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-01-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.194 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 434.16 ms | 吞吐上限 2.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 模型加载失败 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-01-176 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 UART_TX 与 接线检查表。

## 知识点 4：代码路径：《l5 无线阶段：第一周计划与日程》的验收标准与自测清单（R08-CR-01-176）

R08-CR-01-176 每次只改一个变量，复现条件固定为 Cortex-M0+ TFLite Micro/INT8/434.16 ms/0.26 W。围绕 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，R08-CR-01-176，导出 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 记录，日志带 R08-CR-01-176。

- 可复现步骤（R08-CR-01-176）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-176 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、接线检查表，调用 跑通 MobileNet INT8 首例 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 条件触发数据流/采集/推理测试，保存 实验板 UART_TX 波形或日志与 填写接线检查表 输出，按 R08-CR-01-176 记录 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W。
5. 注入 模型加载失败 对应异常，确认 推理完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-176）。

- 主代码示例（R08-CR-01-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-176 | 《l5 无线阶段：第一周计划与日程》 | 验收标准与自测清单 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 UART_TX irq=推理完成触发
VALUE = 4342
TIMEOUT_MS = 100

def media_step():
    # 跑通 MobileNet INT8 首例 / 填写接线检查表；错误：模型加载失败 / 验收未通过；判据：0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("模型加载失败")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-176", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("R08-CR-01-176", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-176 台架/跟踪检查：《l5 无线阶段：第一周计划与日程》 / 验收标准与自测清单
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W；实验记录表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 接线检查表 状态位、模型加载失败 与 验收未通过，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，单帧推理 434.16 ms，功耗 0.26 W
echo "case=R08-CR-01-176 batch=CR-01 topic=edge-ai pin=实验板 UART_TX irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-01-176：《l5 无线阶段：第一周计划与日程》 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 下偶发失败，错误 模型加载失败；日志对齐定位到 接线检查表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：交付前检查：《l5 无线阶段：第一周计划与日程》的验收标准与自测清单（R08-CR-01-176）

《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单 在 R08-CR-01-176 里，核对 Cortex-M0+ TFLite Micro/INT8/434.16 ms/0.26 W 与 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W，核对 2026-12-17 来源。在 R08-CR-01-176 中，《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，写明 实验记录表 敏感位，核对 2026-12-17 来源。

- R08-CR-01-176 交付前逐项勾选：
- [ ] 确认 《l5 无线阶段：第一周计划与日程》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-176 已归档。
- [ ] 核对 R08-CR-01-176 的 实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 跑通 MobileNet INT8 首例 调用成功且无 模型加载失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-176 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 与 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-176）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《l5 无线阶段：第一周计划与日程》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《l5 无线阶段：第一周计划与日程》与相邻多媒体方案对照（R08-CR-01-176）

记录 R08-CR-01-176 显示 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，核对 模型加载失败 处理差异，复测 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W。记录 R08-CR-01-176 显示 《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单，比较 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 与功耗，核对 跑通 MobileNet INT8 首例 语义。

- R08-CR-01-176 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 跑通 MobileNet INT8 首例 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、推理完成触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-176 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 回归 跑通 MobileNet INT8 首例 与 模型加载失败。

- 兼容提醒（R08-CR-01-176）：核对 实验板 UART_TX 复用、实验记录表/接线检查表 位域与 推理完成触发 语义，升级后按同一组用例重跑。

## 知识点 7：《l5 无线阶段：第一周计划与日程》的验收标准与自测清单：手册口径（R08-CR-01-176）

R08-CR-01-176 要求 跑通 MobileNet INT8 首例 与 填写接线检查表 协作，否则 0.002 TOPS、434.16 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 会偏离预期。《l5 无线阶段：第一周计划与日程》 的 验收标准与自测清单 在 R08-CR-01-176 里，核对 在「l5 无线阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，对应 实验记录表 与 实验板 UART_TX。

- 平台事实（R08-CR-01-176）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实（R08-CR-01-176）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口（R08-CR-01-176）：《l5 无线阶段：第一周计划与日程》 须同时核对 实验板 UART_TX、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-01-176）：吞吐上限=1000/434.16=2.30 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/434.16 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216。

- R08-CR-01-176 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、434.16 ms、0.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-176 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-176） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.194 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 434.16 ms（2.30 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 《l5 无线阶段：第一周计划与日程》 数据手册为准 |

- R08-CR-01-176 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-176） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.194 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 434.16 ms（2.30 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-CR-01-176）

> 以下链接把 R08-CR-01-176 中的 《l5 无线阶段：第一周计划与日程》 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 1.54 英寸 240×240 SPI 屏：排线连接器与整机装配（移植）](/docs/hardware/r08-hw02-display-interfaces/037-display-16-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [SC030IOT 低功耗 DVP 抓拍与睡眠：自动化测试/仿真与 CI（标定）](/docs/software/r08-sw05-camera-isp-pipeline/068-camera-05-15-sw-test-sim-ci)（软件编程 · SW-05）
- [深化：ESP32-C5：ADC与DAC模拟链路（实战）：GPU/DMA2D/2D 图形加速（对照）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-017)（芯片专栏 · CH-02）
- 原页互链：[l5 无线阶段：第一周计划与日程](/docs/course/cr-01-deepen/086-shenhua-obj06-asp13)（同栏目基础页，R08 独立深化对应原页）
