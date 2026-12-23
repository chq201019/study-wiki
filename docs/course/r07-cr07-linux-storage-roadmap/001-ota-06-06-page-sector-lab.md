---
category: course
description: Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- course
- cr-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- platform/course
- new
title: Linux 路线第 6 站 A/B rootfs 升级：页/扇区/块边界实验（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 6 站 A/B rootfs 升级：页/扇区/块边界实验（长稳）

> 记录：CR-07 的 Linux 路线第 6 站 A/B rootfs 升级在页/扇区/块边界实验上围绕分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

 索引：page-sector-lab；页/扇区/块边界实验；长稳；Linux 路线第 6 站 A/B rootfs 升级；验收评分表；故障复盘表；创建第一个 Flash 读写实验；填写验收复盘表；实验板 SCK；实验 tick 中断；验收未通过；828657ad65a5；校验 2b94f5c07471843e95514b73；指纹 b49e58bc47e43803cb5b422f。0x2b94f5c07471843e95514b73 0xb49e58bc47e43803cb5b422f 0x828657ad65a5 0x2b94f5c07471828657。

## 知识点 1：Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验：长稳适用条件

 处理 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验时，先固定实验板 SCK 电平与验收评分表复位值，与验收未通过的恢复路径一并检查。面向 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，以 1.8 V 供电与故障复盘表状态为起判条件，与验收未通过的恢复路径一并检查。

- 记录号：；对象：Linux 路线第 6 站 A/B rootfs 升级（CR-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退。
- 目标模式：长稳；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、验收评分表读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 6 站 A/B rootfs 升级（CR-07）：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 验收评分表与故障复盘表；接口调用创建第一个 Flash 读写实验 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 SCK；中断/事件实验 tick 中断 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验：手册口径

 处理 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验时，把创建第一个 Flash 读写实验与填写验收复盘表的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验在里，从验收评分表与故障复盘表的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口：Linux 路线第 6 站 A/B rootfs 升级须同时核对实验板 SCK、验收评分表与故障复盘表的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 路线第 6 站 A/B rootfs 升级数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验数据表与误差

 面向 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。针对 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 验收未通过 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 SCK 与故障复盘表。

## 知识点 4：Linux 路线第 6 站 A/B rootfs 升级的长稳证据链与复盘

 针对 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，按清单逐项勾选并保存证据，缺一项证据不得放行。处理 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 Linux 路线第 6 站 A/B rootfs 升级型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与故障复盘表，确认创建第一个 Flash 读写实验调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成长稳边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 6 站 A/B rootfs 升级的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验边界与恢复

 面向 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，先查故障复盘表状态位与验收未通过的触发条件，保存现场后再决定是否更换器件。针对 Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，先查故障复盘表状态位与验收未通过的触发条件，必要时降低频率或延长超时定位。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、验收评分表未使能 | 读回验收评分表与故障复盘表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查实验 tick 中断事件计数、实验板 SCK 波形与创建第一个 Flash 读写实验返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 6：Linux 路线第 6 站 A/B rootfs 升级在寿命、速率与掉电间的权衡

按的记录，Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次用例做移植回归，记录替代料批次与供货周期。在中，Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、实验 tick 中断与填写验收复盘表语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归创建第一个 Flash 读写实验与验收未通过。

- 兼容提醒：核对实验板 SCK 复用、验收评分表/故障复盘表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：页/扇区/块边界实验实操：Linux 路线第 6 站 A/B rootfs 升级接线与初始化

Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验在里，先执行创建第一个 Flash 读写实验完成最小初始化，将结果写入验收记录与归档。按的记录，Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对实验板 SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、故障复盘表，调用创建第一个 Flash 读写实验并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存实验板 SCK 波形或日志与填写验收复盘表输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入验收未通过对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 路线第 6 站 A/B rootfs 升级 | 页/扇区/块边界实验 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=故障复盘表 pin=实验板 SCK irq=实验 tick 中断；创建第一个 Flash 读写实验 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    print("", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 路线第 6 站 A/B rootfs 升级 / 页/扇区/块边界实验
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；验收评分表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 故障复盘表 状态位、验收未通过 与 接线错误，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=CR-07 topic=ota pin=实验板 SCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障：Linux 路线第 6 站 A/B rootfs 升级的页/扇区/块边界实验出现验收未通过，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存故障复盘表状态与实验板 SCK 波形后排除外围，确认创建第一个 Flash 读写实验返回值被忽略，补错误检查后通过。

## 交叉链接

> 以下链接把中的 Linux 路线第 6 站 A/B rootfs 升级与页/扇区/块边界实验放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [25AA256 SPI EEPROM 接线：Flash 寿命/坏块与数据保留（清单）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-045)（硬件开发 · HW-03）
- [基础单元测试：网络协议与通信](/docs/software/sw-01-deepen/025-shenhua-obj16-asp15)（软件编程 · SW-01）
- [Linux rootfs 扩容与分区工具：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch07-linux-soc-storage/007-sdcard-09-13-linux-mtd-fs-map)（芯片专栏 · CH-07）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 路线项目 1 工业网关存储：项目里程碑与作品](./002-ota-09-14-storage-project-milestone.md)
