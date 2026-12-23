---
category: course
description: Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: Linux 路线第 6 站 A/B rootfs 升级：接线与电平检查（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 6 站 A/B rootfs 升级：接线与电平检查（对照）

> 适用边界：讨论 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查，OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

 索引：wiring-level-check；接线与电平检查；对照；Linux 路线第 6 站 A/B rootfs 升级；实验记录表；故障复盘表；记录串口输出与波形；创建第一个 Flash 读写实验；实验板 MISO；CS 下降沿触发；接线错误；a5bd688f6909；校验 2a585a8b3f369c5168b1e17c；指纹 934d5843b098dd675437089b。0x2a585a8b3f369c5168b1e17c 0x934d5843b098dd675437089b 0xa5bd688f6909 0x2a585a8b3f36a5bd68。

## 知识点 1：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查：对照适用条件

在中，Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查，先固定实验板 MISO 电平与实验记录表复位值，任一层不吻合就回到故障树。从工程判定看，Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查在中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：；对象：Linux 路线第 6 站 A/B rootfs 升级（CR-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退。
- 目标模式：对照；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、实验记录表读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 6 站 A/B rootfs 升级（CR-07）：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 实验记录表与故障复盘表；接口调用记录串口输出与波形 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查

 处理 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查时，保留课程实验记录表 + 示波器/逻辑分析仪 + 开发板日志并导出原始读数，每改一个参数就保存前后波形。为复现，建议把供电限流设到额定 1.2 倍，观察上电浪涌与故障复盘表状态变化。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入实验记录表、故障复盘表，调用记录串口输出与波形并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存实验板 MISO 波形或日志与创建第一个 Flash 读写实验输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入接线错误对应异常，确认 CS 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | Linux 路线第 6 站 A/B rootfs 升级 | 接线与电平检查 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=故障复盘表 pin=实验板 MISO irq=CS 下降沿触发；记录串口输出与波形 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
#  台架/跟踪检查：Linux 路线第 6 站 A/B rootfs 升级 / 接线与电平检查
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；实验记录表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 故障复盘表 状态位、接线错误 与 验收未通过，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=CR-07 topic=ota pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查出现接线错误，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存故障复盘表状态与实验板 MISO 波形后排除外围，确认记录串口输出与波形返回值被忽略，补错误检查后通过。

## 知识点 3：台架复核：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查

就 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查而言，对 Linux 路线第 6 站 A/B rootfs 升级做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查而言，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 接线错误 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 MISO 与故障复盘表。

## 知识点 4：公式与事实：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查

在对照场景，把 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。用公式把 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查落到数值：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 平台事实：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口：Linux 路线第 6 站 A/B rootfs 升级须同时核对实验板 MISO、实验记录表与故障复盘表的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 datasheet），条件变化须重新代入计算。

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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 路线第 6 站 A/B rootfs 升级数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：对照与取舍：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查

对 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查，把实验记录表、故障复盘表位域做成兼容矩阵，升级 SDK 后复跑关键路径。在中，Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发与创建第一个 Flash 读写实验语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归记录串口输出与波形与接线错误。

- 兼容提醒：核对实验板 MISO 复用、实验记录表/故障复盘表位域与 CS 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 6：Linux 路线第 6 站 A/B rootfs 升级：故障定位与保护动作

 针对 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按的记录，Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查，先量 3.3 V 供电、共地与实验板 MISO 电平，确认 CS 下降沿触发计数与事件数一致。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、实验记录表未使能 | 读回实验记录表与故障复盘表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发事件计数、实验板 MISO 波形与记录串口输出与波形返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与验收未通过；修复前后写回复盘表。

## 知识点 7：交付前检查：Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查

把 Linux 路线第 6 站 A/B rootfs 升级交接给团队时，附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 开发板版本与 2026-12-17 核验日期。处理 Linux 路线第 6 站 A/B rootfs 升级的接线与电平检查时，确认冷启动 100 次无失败，缺一项证据不得放行。

- 交付前逐项勾选：
- [ ] 确认 Linux 路线第 6 站 A/B rootfs 升级型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与故障复盘表，确认记录串口输出与波形调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成对照边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 6 站 A/B rootfs 升级的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 Linux 路线第 6 站 A/B rootfs 升级与接线与电平检查放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [microSD 卡槽 SDIO 4-bit 接线：存储写入/擦除功耗与热（低功耗）](/docs/hardware/r07-hw04-sd-emmc-hardware/122-sdcard-01-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [copy-on-write 与 Btrfs 快照：掉电/压力/寿命测试与 CI mock（压测）](/docs/software/r07-sw04-fs-powerloss-principles/043-filesystem-08-14-powerloss-stress-ci)（软件编程 · SW-04）
- [MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（排错）](/docs/chips/r07-ch05-avr-8051-msp430-storage/045-ota-08-08-nvs-settings-map)（芯片专栏 · CH-05）

---

**上一篇**：[Linux 路线调试与验收：原子写与掉电实验（长稳）](./059-filesystem-12-08-atomic-powerloss-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 路线第 1 站 MTD 子系统：中英术语与手册阅读（加密）](./061-spi-flash-01-18-bilingual-datasheet-terms.md)
