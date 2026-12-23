---
category: course
description: 存储路线第 1 站 Flash 基础的学习目标与先修评估：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- course
- cr-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- topic/secure
- secure
- platform/course
- new
title: 存储路线第 1 站 Flash 基础：学习目标与先修评估（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 1 站 Flash 基础：学习目标与先修评估（加密）

> 结论先行：面向 **存储路线第 1 站 Flash 基础** 的 **学习目标与先修评估**，在存储课程路线（实验与验收记录） 上以 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次给出可复算的存储边界与排错路径。

 索引：storage-goals-prereq；学习目标与先修评估；加密；存储路线第 1 站 Flash 基础；接线检查表；故障复盘表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 CS；掉电测试触发；验收未通过；39d378180659；校验 6165ea425b2c73560e2f01e3；指纹 a5a74ce05dd765e7313d0a61。0x6165ea425b2c73560e2f01e3 0xa5a74ce05dd765e7313d0a61 0x39d378180659 0x6165ea425b2c39d378。

## 知识点 1：存储路线第 1 站 Flash 基础 · 学习目标与先修评估：加密结论与边界

面向存储路线第 1 站 Flash 基础的学习目标与先修评估，不用“应该能跑”判断，而要求实验板 CS 波形、接线检查表读回与日志三类证据。对存储路线第 1 站 Flash 基础做学习目标与先修评估时，要求记录对象型号、接线检查表复位值、实验板 CS 外围电路与加密条件。

- 记录号：；对象：存储路线第 1 站 Flash 基础（CR-04 / SPI/QSPI Flash 存储）。
- 关键约束：NOR/NAND 区别、SPI 接法、JEDEC ID、扇区/页、擦写寿命 10 万次、2 个实验与 5 题。
- 目标模式：加密；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、接线检查表读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 1 站 Flash 基础（CR-04）：NOR/NAND 区别、SPI 接法、JEDEC ID、扇区/页、擦写寿命 10 万次、2 个实验与 5 题 |
| F2 关键条件 | 2 MB NAND Flash，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | 接线检查表与故障复盘表；接口调用填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 CS；中断/事件掉电测试触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：存储路线第 1 站 Flash 基础的学习目标与先修评估

代码按存储课程路线（实验与验收记录） 的填写验收复盘表组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑。在的加密版本里，参数按 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入接线检查表、故障复盘表，调用填写验收复盘表并立即读回。
4. 以 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与创建第一个 Flash 读写实验输出，按记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入验收未通过对应异常，确认掉电测试触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 存储路线第 1 站 Flash 基础 | 学习目标与先修评估 | 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 2048
PAGE_B = 512
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=故障复盘表 pin=实验板 CS irq=掉电测试触发；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次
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
    print("", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 1 站 Flash 基础 / 学习目标与先修评估
# 期望：2 MB、页 512 B、50 MHz、擦 600 ms、100000 次；接线检查表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、验收未通过 与 接线错误，再记录 2 MB NAND Flash，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 20 年
echo "case= batch=CR-04 topic=spi-flash pin=实验板 CS irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例：加密验证中存储路线第 1 站 Flash 基础触发“验收未通过”；现场先量 3.3 V 与实验板 CS，再用课程实验记录表 + 示波器/逻辑分析仪 + 开发板观察掉电测试触发与日志，读回接线检查表发现配置位未生效，修正后恢复 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次。

## 知识点 3：存储路线第 1 站 Flash 基础的学习目标与先修评估边界与恢复

 面向存储路线第 1 站 Flash 基础的学习目标与先修评估，先量 3.3 V 供电、共地与实验板 CS 电平，修复后追加一条回归测试。存储路线第 1 站 Flash 基础的学习目标与先修评估在里，先量 3.3 V 供电、共地与实验板 CS 电平，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、接线检查表未使能 | 读回接线检查表与故障复盘表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查掉电测试触发事件计数、实验板 CS 波形与填写验收复盘表返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 4：对照与取舍：存储路线第 1 站 Flash 基础的学习目标与先修评估

对存储路线第 1 站 Flash 基础的学习目标与先修评估，把接线检查表、故障复盘表位域做成兼容矩阵，升级 SDK 后复跑关键路径。对照实验显示，存储路线第 1 站 Flash 基础在 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、掉电测试触发与创建第一个 Flash 读写实验语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次回归填写验收复盘表与验收未通过。

- 兼容提醒：核对实验板 CS 复用、接线检查表/故障复盘表位域与掉电测试触发语义，升级后按同一组用例重跑。

## 知识点 5：学习目标与先修评估背后的接线检查表与2 MB、页 512 B、50 MHz、擦 600 ms、100000 次

在中，存储路线第 1 站 Flash 基础的学习目标与先修评估，结合读 6.2 MB/s、擦 600 ms、耐久 100000 次理解介质行为，必要时回退到最小读写验证。处理存储路线第 1 站 Flash 基础的学习目标与先修评估时，把填写验收复盘表与创建第一个 Flash 读写实验的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储路线第 1 站 Flash 基础须同时核对实验板 CS、接线检查表与故障复盘表的读回条件。
- 公式展开：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- 的公式口径按 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序页写 1.2 ms，扇区擦除 600 ms；耐久与保留擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以存储路线第 1 站 Flash 基础数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：台架复核：存储路线第 1 站 Flash 基础的学习目标与先修评估

验收存储路线第 1 站 Flash 基础的学习目标与先修评估时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核存储路线第 1 站 Flash 基础的学习目标与先修评估时，对照 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范核对版本与测试条件，确认数值适用于 2026-12-17。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与故障复盘表。

## 知识点 7：存储路线第 1 站 Flash 基础的加密证据链与复盘

对存储路线第 1 站 Flash 基础的学习目标与先修评估做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。存储路线第 1 站 Flash 基础的学习目标与先修评估在里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认存储路线第 1 站 Flash 基础型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与故障复盘表，确认填写验收复盘表调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 2 MB、页 512 B、50 MHz、擦 600 ms、100000 次与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成加密边界测试：3.3 V 拉偏、满盘/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 1 站 Flash 基础的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的存储路线第 1 站 Flash 基础与学习目标与先修评估放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC Boot 分区与启动引脚：存储接口引脚与供电](/docs/hardware/r07-hw04-sd-emmc-hardware/166-ota-10-01-storage-pin-power)（硬件开发 · HW-04）
- [固件打包 CLI 工具：HTTP/MQTT OTA 下载与断点续传（验收）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-018)（软件编程 · SW-09）
- [RP2040 MicroPython 存储：实测基线与验收（加密）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-001)（芯片专栏 · CH-03）

---

**上一篇**：[存储路线第 4 站 LittleFS：学习目标与先修评估（长稳）](./046-filesystem-04-01-storage-goals-prereq.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线第 3 站 SD/eMMC：坏块与磨损实验（坏块）](./048-sdcard-03-09-badblock-wear-lab.md)
