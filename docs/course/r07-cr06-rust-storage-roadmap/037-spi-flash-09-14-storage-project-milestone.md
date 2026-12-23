---
category: course
description: Rust 路线 Cargo 与工具链的项目里程碑与作品：面向 CR-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- course
- cr-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/course
- new
title: Rust 路线 Cargo 与工具链：项目里程碑与作品（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线 Cargo 与工具链：项目里程碑与作品（清单）

> 先看结论：Rust 路线 Cargo 与工具链做项目里程碑与作品时，先量实验板 CS 与 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次，再读验收评分表/接线检查表确认配置已生效。

 索引：storage-project-milestone；项目里程碑与作品；清单；Rust 路线 Cargo 与工具链；验收评分表；接线检查表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 CS；实验 tick 中断；接线错误；6dc7d5896dc6；校验 f038f1921f6a41447340ffea；指纹 6a558a84d9865823e63a2c9d。0xf038f1921f6a41447340ffea 0x6a558a84d9865823e63a2c9d 0x6dc7d5896dc6 0xf038f1921f6a6dc7d5。

## 知识点 1：项目里程碑与作品落点：Rust 路线 Cargo 与工具链判定口径

 对 Rust 路线 Cargo 与工具链的验收条件固定为 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次，并绑定存储课程路线（实验与验收记录） 与 2026-12-17 资料版本。在中，Rust 路线 Cargo 与工具链的项目里程碑与作品，把项目里程碑与作品拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：；对象：Rust 路线 Cargo 与工具链（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：cargo 1.85、rustup target thumbv7em-none-eabihf、probe-rs 0.27、embedded-hal 1.0 版本核验。
- 目标模式：清单；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、验收评分表读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线 Cargo 与工具链（CR-06）：cargo 1.85、rustup target thumbv7em-none-eabihf、probe-rs 0.27、embedded-hal 1.0 版本核验 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | 验收评分表与接线检查表；接口调用创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 CS；中断/事件实验 tick 中断 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 路线 Cargo 与工具链与相邻存储方案对照

 针对 Rust 路线 Cargo 与工具链的项目里程碑与作品，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。在中，Rust 路线 Cargo 与工具链的项目里程碑与作品，把验收评分表、接线检查表位域做成兼容矩阵，兼容接线错误的错误处理语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、实验 tick 中断与记录串口输出与波形语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次回归创建第一个 Flash 读写实验与接线错误。

- 兼容提醒：核对实验板 CS 复用、验收评分表/接线检查表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 3：Rust 路线 Cargo 与工具链的项目里程碑与作品归档与下一步

验收记录需包含失败用例与恢复时间：Rust 路线 Cargo 与工具链在过载/断电/错配置下能否自恢复是稳定性关键。针对 Rust 路线 Cargo 与工具链的项目里程碑与作品，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 Rust 路线 Cargo 与工具链型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与接线检查表，确认创建第一个 Flash 读写实验调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次与 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成清单边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线 Cargo 与工具链的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 路线 Cargo 与工具链的清单台架与判据

Rust 路线 Cargo 与工具链的项目里程碑与作品在里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。对 Rust 路线 Cargo 与工具链的项目里程碑与作品做稳定性测试，连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与接线检查表。

## 知识点 5：Rust 路线 Cargo 与工具链常见失败模式与验收未通过

按的记录，Rust 路线 Cargo 与工具链的项目里程碑与作品，确认时钟、写保护与空间余量，恢复后按同一组用例回归。在中，Rust 路线 Cargo 与工具链的项目里程碑与作品，对比正常与失败现场的验收评分表读回，修复后追加一条回归测试。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、验收评分表未使能 | 读回验收评分表与接线检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查实验 tick 中断事件计数、实验板 CS 波形与创建第一个 Flash 读写实验返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次与接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与验收未通过；修复前后写回复盘表。

## 知识点 6：可复现步骤：Rust 路线 Cargo 与工具链的项目里程碑与作品

 处理 Rust 路线 Cargo 与工具链的项目里程碑与作品时，把超时设为 100 ms 并检查返回值，完成后用验收未通过注入边界测试。对 Rust 路线 Cargo 与工具链的项目里程碑与作品，把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-06 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、接线检查表，调用创建第一个 Flash 读写实验并立即读回。
4. 以 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与记录串口输出与波形输出，按记录 JEDEC/ID、页 2048 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入接线错误对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Rust 路线 Cargo 与工具链 | 项目里程碑与作品 | 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 16384
PAGE_B = 2048
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=接线检查表 pin=实验板 CS irq=实验 tick 中断；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次
    if pages <= 0:
        raise OSError("接线错误")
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
#  台架/跟踪检查：Rust 路线 Cargo 与工具链 / 项目里程碑与作品
# 期望：16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次；验收评分表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 验收未通过，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 10000 次，保留 10 年
echo "case= batch=CR-06 topic=spi-flash pin=实验板 CS irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例：清单验证中 Rust 路线 Cargo 与工具链触发“接线错误”；现场先量 3.3 V 与实验板 CS，再用课程实验记录表 + 示波器/逻辑分析仪 + 开发板观察实验 tick 中断与日志，读回验收评分表发现配置位未生效，修正后恢复 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次。

## 知识点 7：从验收评分表看Rust 路线 Cargo 与工具链的项目里程碑与作品

若把 Rust 路线 Cargo 与工具链的项目里程碑与作品写成初始化序列，的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。在中，Rust 路线 Cargo 与工具链的项目里程碑与作品，把创建第一个 Flash 读写实验与记录串口输出与波形的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口：Rust 路线 Cargo 与工具链须同时核对实验板 CS、验收评分表与接线检查表的读回条件。
- 公式展开：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- 的公式口径按 16 MB、页 2048 B、20 MHz、擦 600 ms、10000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序页写 2 ms，扇区擦除 600 ms；耐久与保留擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 路线 Cargo 与工具链数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接

> 以下链接把中的 Rust 路线 Cargo 与工具链与项目里程碑与作品放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Modbus RTU / TCP：帧格式、功能码与调试](/docs/hardware/fieldbus/02-modbus)（硬件开发 · HW-04）
- [动态内存管理](/docs/software/c/dynamic-memory)（软件编程 · SW-01）
- [MSP430F5529 内部 Flash 与 BSL：擦写时间与性能基线（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/002-ota-08-19-erase-time-perf-baseline)（芯片专栏 · CH-05）

---

**上一篇**：[Rust 路线第 6 站 OTA 状态机：能力地图与面试（长稳）](./036-ota-06-20-capability-interview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust 路线第 6 站 OTA 状态机：接线与电平检查（排错）](./038-ota-06-04-wiring-level-check.md)
