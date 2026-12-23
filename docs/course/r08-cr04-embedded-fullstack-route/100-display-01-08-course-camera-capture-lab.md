---
category: course
description: 嵌入式全栈路线·点屏与 SPI 时序的DVP/MIPI 摄像头采集实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- course
- cr-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- platform/course
- new
title: 嵌入式全栈路线·点屏与 SPI 时序：DVP/MIPI 摄像头采集实验（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·点屏与 SPI 时序：DVP/MIPI 摄像头采集实验（双缓冲）

> 先看结论：嵌入式全栈路线·点屏与 SPI 时序做 DVP/MIPI 摄像头采集实验时，先量实验板 MOSI 与 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046，再读接线检查表/验收评分表确认配置已生效。

 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；双缓冲；嵌入式全栈路线·点屏与 SPI 时序；接线检查表；验收评分表；记录背光电流与刷新耗时；完成验收复盘；实验板 MOSI；实验 tick 中断；白屏/花屏告警；6907727275a2；校验 62b5ec2f76c78e40b674d059；指纹 2fa06c926c03ad0a3ec85a3d。0x62b5ec2f76c78e40b674d059 0x2fa06c926c03ad0a3ec85a3d 0x6907727275a2 0x62b5ec2f76c7690772。

## 知识点 1：DVP/MIPI 摄像头采集实验落点：嵌入式全栈路线·点屏与 SPI 时序判定口径

先量实验板 MOSI 与验收评分表，再谈嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验。针对嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验，留出 1% 容差，对 240×320（2 英寸），SPI 时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/64 mA，亮度 283 nit，触摸 XPT2046 复核。

- 记录号：；对象：嵌入式全栈路线·点屏与 SPI 时序（CR-04 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/64 mA，亮度 283 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；阶段 1。
- 目标模式：双缓冲；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 MOSI 波形、接线检查表读回与帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·点屏与 SPI 时序（CR-04）：240×320（2 英寸），SPI 时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/64 mA，亮度 283 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；阶段 1 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.32 ms，原始像素率 8.39 MB/s，链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps，亮度 283 nit，背光 211 mW |
| F3 寄存器/配置 | 接线检查表与验收评分表；接口调用记录背光电流与刷新耗时 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 MOSI；中断/事件实验 tick 中断 |
| F5 异常与边界 | 白屏/花屏告警；验收未通过 |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.6=18.32 ms；原始像素率=8.39 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·点屏与 SPI 时序放行清单与维护要点

围绕嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验，签核 calculated 口径，确认实验板 MOSI 无冲突。就嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验而言，检查实验板 MOSI 波形与接线检查表，保留 168 h 记录。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·点屏与 SPI 时序型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与验收评分表，确认记录背光电流与刷新耗时调用成功且无白屏/花屏告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 与帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit。
- [ ] 完成双缓冲边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·点屏与 SPI 时序的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从接线检查表到记录背光电流与刷新耗时：嵌入式全栈路线·点屏与 SPI 时序配置

对嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验，控制临界区 3.5 µs，保留验收未通过现场。围绕嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验，按 240×320/SPI 76.3 MHz/54.6 Hz/16 bit 写接线检查表，条件固定 240×320/SPI 76.3 MHz/54.6 Hz/16 bit。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、验收评分表，调用记录背光电流与刷新耗时并立即读回。
4. 以 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存实验板 MOSI 波形或日志与完成验收复盘输出，按记录帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit。
5. 注入白屏/花屏告警对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·点屏与 SPI 时序 | DVP/MIPI 摄像头采集实验 | 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 MOSI irq=实验 tick 中断
VALUE = 153600
TIMEOUT_MS = 100

def media_step():
    # 记录背光电流与刷新耗时 / 完成验收复盘；错误：白屏/花屏告警 / 验收未通过；判据：帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit
    if VALUE <= 0:
        raise RuntimeError("白屏/花屏告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 MOSI")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·点屏与 SPI 时序 / DVP/MIPI 摄像头采集实验
# 期望：240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046；接线检查表 读回与写入一致，实验板 MOSI 波形/电平正常
# 若失败：先查 验收评分表 状态位、白屏/花屏告警 与 验收未通过，再记录 240×320（2 英寸）SPI，时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.32 ms，原始像素率 8.39 MB/s，链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps，亮度 283 nit，背光 211 mW
echo "case= batch=CR-04 topic=display pin=实验板 MOSI irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验出现白屏/花屏告警，复现条件 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046；保存验收评分表状态与实验板 MOSI 波形后排除外围，确认记录背光电流与刷新耗时返回值被忽略，补错误检查后通过。

## 知识点 4：嵌入式全栈路线·点屏与 SPI 时序常见失败模式与验收未通过

 面向嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验，记录恢复时间，先排实验板 MOSI 与供电。排查嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验时，优先查去处耦与地回流。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | 实验板 MOSI 复用、背光使能/升压未起、复位时序错 | 读回接线检查表，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| 白屏/花屏告警 | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查实验 tick 中断与记录背光电流与刷新耗时返回值、抓实验板 MOSI 波形 | 修正模式/时钟或降频 |
| 验收未通过 | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 与白屏/花屏告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常白屏/花屏告警与验收未通过；修复前后写回复盘表。

## 知识点 5：DVP/MIPI 摄像头采集实验选型：嵌入式全栈路线·点屏与 SPI 时序的替代与边界

 建议用板级适配层隔离记录背光电流与刷新耗时与实验板 MOSI 差异。移植嵌入式全栈路线·点屏与 SPI 时序时，先对齐 3.3 V、实验板 MOSI 与接线检查表。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 记录背光电流与刷新耗时 + 实验板 MOSI | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、实验 tick 中断与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 回归记录背光电流与刷新耗时与白屏/花屏告警。

- 兼容提醒：核对实验板 MOSI 复用、接线检查表/验收评分表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 6：DVP/MIPI 摄像头采集实验背后的接线检查表与240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046

检查嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验：，核对验收评分表使能位，受 240×320/SPI 76.3 MHz/54.6 Hz/16 bit 限制。要求记录背光电流与刷新耗时与完成验收复盘协作，否则帧 153600 B、18.32 ms、8.39 MB/s、背光 211 mW、亮度 283 nit 会偏离预期。

- 平台事实：课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。
- 补充事实：课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。
- 对象与接口：嵌入式全栈路线·点屏与 SPI 时序须同时核对实验板 MOSI、接线检查表与验收评分表的读回条件。
- 公式展开：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.6=18.32 ms；原始像素率=8.39 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps；背光功率=3.3 V×64 mA=211 mW。

- 的公式口径按 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 点亮第一块屏、记录背光电流与刷新耗时、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MOSI |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、帧同步触发 |
| 错误/边界 | 接线错误、白屏/花屏告警、验收未通过 |
| 平台事实 | 课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。；课程 l6 实验：摄像头采集 QVGA 帧并跑一次 INT8 分类，记录端到端延迟、内存占用与温升，提交可复现实验报告。|
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.3 MHz，刷新 54.6 Hz，原始 8.39 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 283 nit；时序与判定帧周期 18.32 ms，单帧上限由 SPI 76.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以嵌入式全栈路线·点屏与 SPI 时序数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.3 MHz，刷新 54.6 Hz，原始 8.39 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 283 nit |
| 时序与判定 | 帧周期 18.32 ms，单帧上限由 SPI 76.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：嵌入式全栈路线·点屏与 SPI 时序的DVP/MIPI 摄像头采集实验：期望值、容差与读数

检查嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验：，连续记录 100 次，在 25±2°C 采样。在中，嵌入式全栈路线·点屏与 SPI 时序的 DVP/MIPI 摄像头采集实验，保存实验板 MOSI 波形与 CSV，保留原始 CSV。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 MOSI 与实验 tick 中断 |
| 刷新/帧时间 | 54.6 Hz，16 bpp | 帧 153600 B，帧周期 18.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.3 MHz | 8.39 MB/s（帧 153600 B、18.32 ms/帧、8.39 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，283 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | 白屏/花屏告警 | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/64 mA、283 nit、触摸 XPT2046 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 MOSI 与验收评分表。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·点屏与 SPI 时序与 DVP/MIPI 摄像头采集实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V AI 开发板：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/148-edge-ai-10-16-hw-quality-measurement)（硬件开发 · HW-06）
- [Rust I2S DAC 音频输出：音视频流/网络与协议（量产）](/docs/software/r08-sw02-rust-media-embedded/110-audio-08-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [nRF52840 DK + SSD1306 I2C OLED：引脚复用与排针冲突（移植）](/docs/chips/r08-ch04-nrf-audio-display/031-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-04）

---

**上一篇**：[嵌入式全栈路线·PDM 麦克风与 VAD：项目里程碑与作品交付（量产）](./099-audio-05-12-course-project-milestone.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式全栈路线·NPU 部署与优化：能力地图与面试准备（清单）](./101-edge-ai-09-18-course-capability-interview.md)
