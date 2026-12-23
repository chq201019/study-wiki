---
category: course
description: 存储面试题 1 Flash 原理的介质分类与选型图：面向 CR-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- course
- cr-10
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/course
- new
title: 存储面试题 1 Flash 原理：介质分类与选型图（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储面试题 1 Flash 原理：介质分类与选型图（掉电）

> 本页要点：存储面试题 1 Flash 原理在掉电场景下执行介质分类与选型图，核心判据是 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次，读数绑定 datasheet 口径。

 索引：media-selection-map；介质分类与选型图；掉电；存储面试题 1 Flash 原理；实验记录表；故障复盘表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 CS；实验 tick 中断；验收未通过；ed5e44291bb7；校验 8908361e9a2497301249c02b；指纹 2a7d5dc4925699166bb74adf。0x8908361e9a2497301249c02b 0x2a7d5dc4925699166bb74adf 0xed5e44291bb7 0x8908361e9a24ed5e44。

## 知识点 1：介质分类与选型图落点：存储面试题 1 Flash 原理判定口径

在中，存储面试题 1 Flash 原理的介质分类与选型图，把介质分类与选型图拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。处理存储面试题 1 Flash 原理的介质分类与选型图时，把存储面试题 1 Flash 原理放进存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算读 16.6 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：；对象：存储面试题 1 Flash 原理（CR-10 / SPI/QSPI Flash 存储）。
- 关键约束：NOR vs NAND、页 256 B/2 KB、扇区 4 KB、块 64 KB、擦写 10 万次、写放大、JEDEC ID 0x9F，50 道题解析。
- 目标模式：掉电；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、实验记录表读回与 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储面试题 1 Flash 原理（CR-10）：NOR vs NAND、页 256 B/2 KB、扇区 4 KB、块 64 KB、擦写 10 万次、写放大、JEDEC ID 0x9F，50 道题解析 |
| F2 关键条件 | 2 KB NAND Flash，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | 实验记录表与故障复盘表；接口调用填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 CS；中断/事件实验 tick 中断 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储面试题 1 Flash 原理故障树与介质分类与选型图错误码

若存储面试题 1 Flash 原理的介质分类与选型图触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。按的记录，存储面试题 1 Flash 原理的介质分类与选型图，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、实验记录表未使能 | 读回实验记录表与故障复盘表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查实验 tick 中断事件计数、实验板 CS 波形与填写验收复盘表返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 3：一步一验：存储面试题 1 Flash 原理的介质分类与选型图

 处理存储面试题 1 Flash 原理的介质分类与选型图时，检查实验板 CS 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。面向存储面试题 1 Flash 原理的介质分类与选型图，按下面掉电步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入实验记录表、故障复盘表，调用填写验收复盘表并立即读回。
4. 以 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与创建第一个 Flash 读写实验输出，按记录 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入验收未通过对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 存储面试题 1 Flash 原理 | 介质分类与选型图 | 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 2
PAGE_B = 256
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=故障复盘表 pin=实验板 CS irq=实验 tick 中断；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次
    if pages <= 0:
        raise OSError("验收未通过")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储面试题 1 Flash 原理 / 介质分类与选型图
# 期望：2 KB、页 256 B、133 MHz、擦 45 ms、100000 次；实验记录表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、验收未通过 与 接线错误，再记录 2 KB NAND Flash，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case= batch=CR-10 topic=spi-flash pin=实验板 CS irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试：存储面试题 1 Flash 原理在掉电模式出现接线错误；核对供电、时钟与实验板 CS 电平，读回实验记录表/故障复盘表发现填写验收复盘表配置与预期不符，改为 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次后通过。

## 知识点 4：测量记录：介质分类与选型图在存储面试题 1 Flash 原理上的表现

在中，存储面试题 1 Flash 原理的介质分类与选型图，同时记录实验板 CS 波形与实验记录表读回，所有文件名包含记录号与日期。对存储面试题 1 Flash 原理的读写测试，以 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.002 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.002 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与故障复盘表。

## 知识点 5：存储面试题 1 Flash 原理与相邻存储方案对照

对照实验显示，存储面试题 1 Flash 原理在 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次下受介质寿命与接口参数影响明显，替换方案需同条件回归。对存储面试题 1 Flash 原理的介质分类与选型图，检查填写验收复盘表与创建第一个 Flash 读写实验的超时单位与返回码，兼容验收未通过的错误处理语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、实验 tick 中断与创建第一个 Flash 读写实验语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次回归填写验收复盘表与验收未通过。

- 兼容提醒：核对实验板 CS 复用、实验记录表/故障复盘表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 6：存储面试题 1 Flash 原理放行清单与维护要点

在中，存储面试题 1 Flash 原理的介质分类与选型图，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。完成存储面试题 1 Flash 原理的介质分类与选型图后，复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- 交付前逐项勾选：
- [ ] 确认存储面试题 1 Flash 原理型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与故障复盘表，确认填写验收复盘表调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次与 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成掉电边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向存储面试题 1 Flash 原理的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：存储面试题 1 Flash 原理原理：介质分类与选型图与故障复盘表

对存储面试题 1 Flash 原理的介质分类与选型图，指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。针对存储面试题 1 Flash 原理的介质分类与选型图，从实验记录表与故障复盘表的状态位入手，必要时回退到最小读写验证。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储面试题 1 Flash 原理须同时核对实验板 CS、实验记录表与故障复盘表的读回条件。
- 公式展开：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- 的公式口径按 2 KB、页 256 B、133 MHz、擦 45 ms、100000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 介质与容量 0.002 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序页写 0.7 ms，扇区擦除 45 ms；耐久与保留擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以存储面试题 1 Flash 原理数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.002 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接

> 以下链接把中的存储面试题 1 Flash 原理与介质分类与选型图放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [microSD 卡槽 SDIO 4-bit 接线：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/014-sdcard-01-16-storage-testpoint-probe)（硬件开发 · HW-04）
- [POSIX open/read/write/pwrite 入门：写入放大与空间回收/GC（坏块）](/docs/software/r07-sw01-file-storage-programming/169-filesystem-01-12-write-amplification-gc)（软件编程 · SW-01）
- [Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）

---

**上一篇**：[量产认证 3 固件版本管理：能力地图与面试（高速）](./008-ota-08-20-capability-interview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储面试题 1 Flash 原理：常见卡点与突破（验收）](./010-spi-flash-01-16-storage-stuck-points.md)
