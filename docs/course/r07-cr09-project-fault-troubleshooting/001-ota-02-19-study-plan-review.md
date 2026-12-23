---
category: course
description: 项目实战 2 无线 A/B OTA 设备的学习计划与复盘：面向 CR-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- course
- cr-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/resume
- resume
- platform/course
- new
title: 项目实战 2 无线 A/B OTA 设备：学习计划与复盘
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 项目实战 2 无线 A/B OTA 设备：学习计划与复盘

> 先看结论：项目实战 2 无线 A/B OTA 设备做学习计划与复盘时，先量实验板 MISO 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读验收评分表/实验记录表确认配置已生效。

 索引：study-plan-review；学习计划与复盘；基础；项目实战 2 无线 A/B OTA 设备；验收评分表；实验记录表；创建第一个 Flash 读写实验；填写验收复盘表；实验板 MISO；CS 下降沿触发；接线错误；43c8ab4d61ef；校验 39f85bb233e014d7b3b9fa7b；指纹 87bf7361c8841fcac244530d。0x39f85bb233e014d7b3b9fa7b 0x87bf7361c8841fcac244530d 0x43c8ab4d61ef 0x39f85bb233e043c8ab。

## 知识点 1：学习计划与复盘落点：项目实战 2 无线 A/B OTA 设备判定口径

 处理项目实战 2 无线 A/B OTA 设备的学习计划与复盘时，把判据落到 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。面向项目实战 2 无线 A/B OTA 设备的学习计划与复盘，把项目实战 2 无线 A/B OTA 设备放进存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：；对象：项目实战 2 无线 A/B OTA 设备（CR-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：ESP32-S3 1.5 MB 固件+1.5 MB 双分区，HTTPS 断点续传，回滚 3 次，100 次升级 100 成功。
- 目标模式：基础；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 项目实战 2 无线 A/B OTA 设备（CR-09）：ESP32-S3 1.5 MB 固件+1.5 MB 双分区，HTTPS 断点续传，回滚 3 次，100 次升级 100 成功 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 验收评分表与实验记录表；接口调用创建第一个 Flash 读写实验 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：项目实战 2 无线 A/B OTA 设备的学习计划与复盘

按的记录，项目实战 2 无线 A/B OTA 设备的学习计划与复盘，用实验板 MISO 电平变化解释 CS 下降沿触发触发，把结论写进 F6 公式行与基线表。就项目实战 2 无线 A/B OTA 设备的学习计划与复盘而言，从验收评分表与实验记录表的状态位入手，这样能解释接线错误的出现条件。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：项目实战 2 无线 A/B OTA 设备须同时核对实验板 MISO、验收评分表与实验记录表的读回条件。
- 公式展开：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以项目实战 2 无线 A/B OTA 设备数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：项目实战 2 无线 A/B OTA 设备的基础台架与判据

就项目实战 2 无线 A/B OTA 设备的学习计划与复盘而言，同时记录实验板 MISO 波形与验收评分表读回，所有文件名包含记录号与日期。在的复核表里，项目实战 2 无线 A/B OTA 设备的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 接线错误 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 MISO 与实验记录表。

## 知识点 4：项目实战 2 无线 A/B OTA 设备跨平台对照与选型

项目实战 2 无线 A/B OTA 设备的学习计划与复盘在里，用同一组 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次用例做移植回归，记录替代料批次与供货周期。与裸机轮询方案相比，指出项目实战 2 无线 A/B OTA 设备的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、CS 下降沿触发与填写验收复盘表语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归创建第一个 Flash 读写实验与接线错误。

- 兼容提醒：核对实验板 MISO 复用、验收评分表/实验记录表位域与 CS 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 5：项目实战 2 无线 A/B OTA 设备常见失败模式与验收未通过

按的记录，项目实战 2 无线 A/B OTA 设备的学习计划与复盘，用创建第一个 Flash 读写实验返回值与日志时间戳对齐，确认 CS 下降沿触发计数与事件数一致。若项目实战 2 无线 A/B OTA 设备出现接线错误，先保存实验记录表状态与实验板 MISO 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表未使能 | 读回验收评分表与实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发事件计数、实验板 MISO 波形与创建第一个 Flash 读写实验返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与验收未通过；修复前后写回复盘表。

## 知识点 6：一步一验：项目实战 2 无线 A/B OTA 设备的学习计划与复盘

项目实战 2 无线 A/B OTA 设备的学习计划与复盘在里，调用填写验收复盘表并立即读回状态，将结果写入验收记录与归档。复现项目实战 2 无线 A/B OTA 设备的学习计划与复盘时，先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-09 基线与 2026-12-17 资料版本。
2. 核对实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、实验记录表，调用创建第一个 Flash 读写实验并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存实验板 MISO 波形或日志与填写验收复盘表输出，按记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入接线错误对应异常，确认 CS 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 项目实战 2 无线 A/B OTA 设备 | 学习计划与复盘 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 1536
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=实验记录表 pin=实验板 MISO irq=CS 下降沿触发；创建第一个 Flash 读写实验 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    print("", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：项目实战 2 无线 A/B OTA 设备 / 学习计划与复盘
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、接线错误 与 验收未通过，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=CR-09 topic=ota pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试：项目实战 2 无线 A/B OTA 设备在基础模式出现验收未通过；核对供电、时钟与实验板 MISO 电平，读回验收评分表/实验记录表发现创建第一个 Flash 读写实验配置与预期不符，改为 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次后通过。

## 知识点 7：交付前检查：项目实战 2 无线 A/B OTA 设备的学习计划与复盘

对项目实战 2 无线 A/B OTA 设备的学习计划与复盘做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把项目实战 2 无线 A/B OTA 设备交接给团队时，附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 开发板版本与 2026-12-17 核验日期。

- 交付前逐项勾选：
- [ ] 确认项目实战 2 无线 A/B OTA 设备型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与实验记录表，确认创建第一个 Flash 读写实验调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成基础边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向项目实战 2 无线 A/B OTA 设备的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的项目实战 2 无线 A/B OTA 设备与学习计划与复盘放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 DFU 与外部 Flash：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-023)（硬件开发 · HW-06）
- [TLS 固件下载与证书校验：CRC/ECC/校验和与数据恢复（冷启动）](/docs/software/r07-sw08-rtos-network-storage/096-ota-07-10-crc-ecc-recovery)（软件编程 · SW-08）
- [HC32F460 内部 Flash 与 QSPI：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch06-riscv-domestic-storage/048-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-06）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[故障 5 空间不足 ENOSPC：存储概念与术语表（排错）](./002-filesystem-08-02-storage-concepts-terms.md)
