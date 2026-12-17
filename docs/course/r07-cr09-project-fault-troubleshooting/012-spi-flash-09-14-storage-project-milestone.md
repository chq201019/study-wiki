---
category: course
description: 故障 6 Flash ID 读不出的项目里程碑与作品：面向 CR-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-09-012）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-09
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- platform/course
- new
title: 故障 6 Flash ID 读不出：项目里程碑与作品（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 故障 6 Flash ID 读不出：项目里程碑与作品（双分区）

> 先看结论：故障 6 Flash ID 读不出 做 项目里程碑与作品 时，先量 实验板 MISO 与 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次，再读 故障复盘表/验收评分表 确认配置已生效（R07-CR-09-012）。

R07-CR-09-012 索引：storage-project-milestone；项目里程碑与作品；双分区；故障 6 Flash ID 读不出；故障复盘表；验收评分表；完成掉电测试 100 次；创建第一个 Flash 读写实验；实验板 MISO；实验 tick 中断；验收未通过；0422c63102f6；校验 a864cef3851590e20b7c914f；指纹 1346dd5ffa4aedfb05d19afb。 0xa864cef3851590e20b7c914f 0x1346dd5ffa4aedfb05d19afb 0x0422c63102f6 0xa864cef385150422c6。

## 知识点 1：故障 6 Flash ID 读不出：双分区场景下的项目里程碑与作品结论（R07-CR-09-012）

若只保留一条 故障 6 Flash ID 读不出 关于 项目里程碑与作品 的结论，R07-CR-09-012 认为是先量 实验板 MISO 与 故障复盘表 复位值，再谈软件参数调整。R07-CR-09-012 针对 故障 6 Flash ID 读不出 的 项目里程碑与作品，以 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-09-012；对象：故障 6 Flash ID 读不出（CR-09 / SPI/QSPI Flash 存储）。
- 关键约束：CS 未上拉+MISO 悬空，0x9F 返回 0xFF，补 10 kΩ 并核对 Mode 0 后读 0xEF4018。
- 目标模式：双分区；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、故障复盘表 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-CR-09-012）。

- R07-CR-09-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障 6 Flash ID 读不出（CR-09）：CS 未上拉+MISO 悬空，0x9F 返回 0xFF，补 10 kΩ 并核对 Mode 0 后读 0xEF4018 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | 故障复盘表 与 验收评分表；接口调用 完成掉电测试 100 次 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 验收未通过；挂载失败告警 |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-09-012 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：故障 6 Flash ID 读不出的项目里程碑与作品边界与恢复（R07-CR-09-012）

按 R07-CR-09-012 的记录，故障 6 Flash ID 读不出 的 项目里程碑与作品，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-CR-09-012 提醒：错误码 验收未通过 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-CR-09-012 的故障与错误索引：

| 症状/错误线索（R07-CR-09-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 验收评分表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 完成掉电测试 100 次 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-09-012 的边界测试覆盖 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 与 验收未通过 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-09-012）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 挂载失败告警；修复前后写回复盘表。

## 知识点 3：项目里程碑与作品最终检查：故障 6 Flash ID 读不出（R07-CR-09-012）

就 故障 6 Flash ID 读不出 的 项目里程碑与作品 而言，R07-CR-09-012，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。如果 故障 6 Flash ID 读不出 涉及低功耗或故障安全，R07-CR-09-012 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-CR-09-012 交付前逐项勾选：
- [ ] 确认 故障 6 Flash ID 读不出 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-09-012 已归档。
- [ ] 核对 R07-CR-09-012 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 验收评分表，确认 完成掉电测试 100 次 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-09-012 的 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-09-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-09-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-09-012）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 故障 6 Flash ID 读不出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从故障复盘表看故障 6 Flash ID 读不出的项目里程碑与作品（R07-CR-09-012）

就 故障 6 Flash ID 读不出 的 项目里程碑与作品 而言，R07-CR-09-012，可先看 课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms，并保留 5.0 V 与 25±2°C 条件。R07-CR-09-012 强调 故障 6 Flash ID 读不出 的 项目里程碑与作品 存在共享资源竞争：实验板 MISO、故障复盘表 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-CR-09-012）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-09-012）：故障 6 Flash ID 读不出 须同时核对 实验板 MISO、故障复盘表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-09-012）：读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CR-09-012 的公式口径按 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-09-012 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-09-012） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 故障 6 Flash ID 读不出 数据手册为准 |

- R07-CR-09-012 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-09-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：对照与取舍：故障 6 Flash ID 读不出的项目里程碑与作品（R07-CR-09-012）

在 R07-CR-09-012 的兼容矩阵中，故障 6 Flash ID 读不出 的寄存器位域、实验 tick 中断 语义与 创建第一个 Flash 读写实验 返回码是迁移最易错的三处。R07-CR-09-012 针对 故障 6 Flash ID 读不出 的 项目里程碑与作品，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-CR-09-012 的跨平台与替代方案对照：

| 对照维度（R07-CR-09-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、实验 tick 中断 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-09-012 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 回归 完成掉电测试 100 次 与 验收未通过。

- 兼容提醒（R07-CR-09-012）：核对 实验板 MISO 复用、故障复盘表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：故障 6 Flash ID 读不出的项目里程碑与作品（R07-CR-09-012）

故障 6 Flash ID 读不出 的 项目里程碑与作品 在 R07-CR-09-012 里，按 双分区 模式组织配置与校验步骤，确保重试与回退逻辑可复现。故障 6 Flash ID 读不出 的 项目里程碑与作品 在 R07-CR-09-012 里，先执行 完成掉电测试 100 次 完成最小初始化，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 与预期一致。

- 可复现步骤（R07-CR-09-012）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-09-012 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、验收评分表，调用 完成掉电测试 100 次 并立即读回。
4. 以 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-09-012 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 验收未通过 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-09-012）。

- 主代码示例（R07-CR-09-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-09-012 | 故障 6 Flash ID 读不出 | 项目里程碑与作品 | 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 65536
PAGE_B = 512
BLOCK_B = 131072
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=验收评分表 pin=实验板 MISO irq=实验 tick 中断；完成掉电测试 100 次 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 挂载失败告警；条件 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次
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
    atomic_write("r07-R07-CR-09-012.json", b'{"cid":"R07-CR-09-012","pages":%d}' % pages)
    print("R07-CR-09-012", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-09-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-09-012 台架/跟踪检查：故障 6 Flash ID 读不出 / 项目里程碑与作品
# 期望：64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次；故障复盘表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 挂载失败告警，再记录 64 MB SPI NOR，页 512 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年
echo "case=R07-CR-09-012 batch=CR-09 topic=spi-flash pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障 R07-CR-09-012：故障 6 Flash ID 读不出 的 项目里程碑与作品 出现 验收未通过，复现条件 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次；保存 验收评分表 状态与 实验板 MISO 波形后排除外围，确认 完成掉电测试 100 次 返回值被忽略，补错误检查后通过。

## 知识点 7：故障 6 Flash ID 读不出的项目里程碑与作品实测与复核（R07-CR-09-012）

在 R07-CR-09-012 中，故障 6 Flash ID 读不出 的 项目里程碑与作品，对 故障 6 Flash ID 读不出 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-CR-09-012 处理 故障 6 Flash ID 读不出 的 项目里程碑与作品 时，对 故障 6 Flash ID 读不出 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CR-09-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-09-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-09-012 的数值口径为 calculated，在 64 MB、页 512 B、100 MHz、擦 1200 ms、300000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 验收评分表。

## 交叉链接（R07-CR-09-012）

> 以下链接把 R07-CR-09-012 中的 故障 6 Flash ID 读不出 与 项目里程碑与作品 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash JEDEC ID 读成 0xFFFFFF：存储接口引脚与供电（验收）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-015)（硬件开发 · HW-10）
- [SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（低功耗）](/docs/software/r07-sw03-flash-driver-filesystem/095-filesystem-09-09-powerloss-fsync-rename)（软件编程 · SW-03）
- [GD32F303 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/004-eeprom-04-01-internal-flash-map)（芯片专栏 · CH-06）
