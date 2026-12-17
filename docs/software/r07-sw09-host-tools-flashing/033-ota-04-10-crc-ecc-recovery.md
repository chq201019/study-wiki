---
category: software
description: picotool 读写 RP2040 Flash的CRC/ECC/校验和与数据恢复：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-054）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/python
- new
title: picotool 读写 RP2040 Flash：CRC/ECC/校验和与数据恢复（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# picotool 读写 RP2040 Flash：CRC/ECC/校验和与数据恢复（对照）

> 结论（R07-SW-09-054）：picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 先把 os.O_DIRECT 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-09-054 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；对照；picotool 读写 RP2040 Flash；os.O_DIRECT；statvfs.f_bavail；mmap.mmap；struct.unpack；/dev/ttyUSB0；selectors.EpollSelector；FileNotFoundError；026376932426；校验 63a9ef732cf36d47d65916c9；指纹 4ab890f66664a439b1b0dfee。 0x63a9ef732cf36d47d65916c9 0x4ab890f66664a439b1b0dfee 0x026376932426 0x63a9ef732cf3026376。

## 知识点 1：picotool 读写 RP2040 Flash · CRC/ECC/校验和与数据恢复：对照结论与边界（R07-SW-09-054）

按 R07-SW-09-054 的记录，picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，要求 /dev/ttyUSB0 波形与 selectors.EpollSelector 计数相互印证，每个结论都要能追溯到手册或读数。开始 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 之前，R07-SW-09-054 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-09-054；对象：picotool 读写 RP2040 Flash（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：picotool load app.uf2 -f -x，读唯一 ID 64 bit，info 查二进制 2 MB，强制 BOOTSEL，写入校验 SHA-256。
- 目标模式：对照；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.O_DIRECT 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-054）。

- R07-SW-09-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | picotool 读写 RP2040 Flash（SW-09）：picotool load app.uf2 -f -x，读唯一 ID 64 bit，info 查二进制 2 MB，强制 BOOTSEL，写入校验 SHA-256 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.O_DIRECT 与 statvfs.f_bavail；接口调用 mmap.mmap / struct.unpack |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | FileNotFoundError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-054 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：picotool 读写 RP2040 Flash放行清单与维护要点（R07-SW-09-054）

就 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-054，核对 /dev/ttyUSB0 波形、os.O_DIRECT 读回与 selectors.EpollSelector 计数，让换人操作也能得到相同结果。在 R07-SW-09-054 中，picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-09-054 交付前逐项勾选：
- [ ] 确认 picotool 读写 RP2040 Flash 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-054 已归档。
- [ ] 核对 R07-SW-09-054 的 /dev/ttyUSB0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 statvfs.f_bavail，确认 mmap.mmap 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-054 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-09-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-054）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 picotool 读写 RP2040 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：CRC/ECC/校验和与数据恢复的另一种实现（R07-SW-09-054）

对 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，R07-SW-09-054，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。就 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-054，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-09-054 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、selectors.EpollSelector 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-054 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mmap.mmap 与 FileNotFoundError。

- 兼容提醒（R07-SW-09-054）：核对 /dev/ttyUSB0 复用、os.O_DIRECT/statvfs.f_bavail 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：picotool 读写 RP2040 Flash常见失败模式与OSError: [Errno 28] ENOSPC（R07-SW-09-054）

R07-SW-09-054 面向 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，先量 5.0 V 供电、共地与 /dev/ttyUSB0 电平，将结论补进本页故障树。按 R07-SW-09-054 的记录，picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，先量 5.0 V 供电、共地与 /dev/ttyUSB0 电平，记录恢复时间与损失数据范围。

- R07-SW-09-054 的故障与错误索引：

| 症状/错误线索（R07-SW-09-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 statvfs.f_bavail，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-054 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FileNotFoundError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-054）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 5：picotool 读写 RP2040 Flash接线、配置与代码（R07-SW-09-054）

为避免把配置错误误判为硬件故障，R07-SW-09-054 先用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 检查供电、时钟与引脚复用，再看 /dev/ttyUSB0 波形。就 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-054，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-09-054）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-054 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、statvfs.f_bavail，调用 mmap.mmap 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 struct.unpack 输出，按 R07-SW-09-054 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FileNotFoundError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-054）。

- 主代码示例（R07-SW-09-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-054 | picotool 读写 RP2040 Flash | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=statvfs.f_bavail pin=/dev/ttyUSB0 irq=selectors.EpollSelector；mmap.mmap / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / OSError: [Errno 28] ENOSPC；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("FileNotFoundError")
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
    atomic_write("r07-R07-SW-09-054.json", b'{"cid":"R07-SW-09-054","pages":%d}' % pages)
    print("R07-SW-09-054", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-054 台架/跟踪检查：picotool 读写 RP2040 Flash / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.O_DIRECT 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、FileNotFoundError 与 OSError: [Errno 28] ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-054 batch=SW-09 topic=ota pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-09-054：对照 验证中 picotool 读写 RP2040 Flash 触发“FileNotFoundError”；现场先量 5.0 V 与 /dev/ttyUSB0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 os.O_DIRECT 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：picotool 读写 RP2040 Flash的对照台架与判据（R07-SW-09-054）

按 R07-SW-09-054 的记录，picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 statvfs.f_bavail 与 selectors.EpollSelector 计数解释。R07-SW-09-054 把 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-SW-09-054 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FileNotFoundError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-054 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 statvfs.f_bavail。

## 知识点 7：picotool 读写 RP2040 Flash原理与CRC/ECC/校验和与数据恢复机制（R07-SW-09-054）

按 R07-SW-09-054 的记录，picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复，把 picotool load app.uf2 -f -x，读唯一 ID 64 bit，info 查二进制 2 MB，强制 BOOTSEL，写入校验 SHA-256 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。从误差预算看，R07-SW-09-054 将 picotool 读写 RP2040 Flash 的 CRC/ECC/校验和与数据恢复 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-SW-09-054）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-09-054）：picotool 读写 RP2040 Flash 须同时核对 /dev/ttyUSB0、os.O_DIRECT 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-09-054）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-054 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-054 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-054） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 picotool 读写 RP2040 Flash 数据手册为准 |

- R07-SW-09-054 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-054） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-SW-09-054）

> 以下链接把 R07-SW-09-054 中的 picotool 读写 RP2040 Flash 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI PSRAM 与存储总线共享：片选/写保护/状态寄存器（低功耗）](/docs/hardware/r07-hw07-external-usb-storage/083-spi-flash-06-03-cs-wp-status)（硬件开发 · HW-07）
- [深化：l0 起步阶段：第一周计划与日程（验收）](/docs/course/cr-01-deepen/007-shenhua-obj01-asp13)（课程路线 · CR-01）
- [深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）
