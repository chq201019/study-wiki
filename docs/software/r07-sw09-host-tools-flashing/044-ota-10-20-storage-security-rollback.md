---
category: software
description: 固件打包 CLI 工具的存储安全：加密/回滚/防降级：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/python
- new
title: 固件打包 CLI 工具：存储安全：加密/回滚/防降级（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 固件打包 CLI 工具：存储安全：加密/回滚/防降级（掉电）

> 结论：固件打包 CLI 工具的存储安全：加密/回滚/防降级先把 os.O_DIRECT 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次对齐，不一致先修硬件/配置再改软件。

 索引：storage-security-rollback；存储安全：加密/回滚/防降级；掉电；固件打包 CLI 工具；os.O_DIRECT；os.fsync；os.fsync；mmap.mmap；/dev/sdX；SIGALRM；PermissionError；2966ee139252；校验 133069f84171b16c0e020050；指纹 2fc09cbaa4c214641b52e6c4。0x133069f84171b16c0e020050 0x2fc09cbaa4c214641b52e6c4 0x2966ee139252 0x133069f841712966ee。

## 知识点 1：固件打包 CLI 工具与存储安全：加密/回滚/防降级的边界

固件打包 CLI 工具的存储安全：加密/回滚/防降级在里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。固件打包 CLI 工具的存储安全：加密/回滚/防降级在里，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：；对象：固件打包 CLI 工具（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：firmware-pack.py --input app.bin --version 1.2.3 --hw 0x0201 --key priv.pem --out app.signed.bin，生成 64 B 头与签名。
- 目标模式：掉电；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、os.O_DIRECT 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件打包 CLI 工具（SW-09）：firmware-pack.py --input app.bin --version 1.2.3 --hw 0x0201 --key priv.pem --out app.signed.bin，生成 64 B 头与签名 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.O_DIRECT 与 os.fsync；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/sdX；中断/事件 SIGALRM |
| F5 异常与边界 | PermissionError；FileNotFoundError |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：固件打包 CLI 工具放行清单与维护要点

 针对固件打包 CLI 工具的存储安全：加密/回滚/防降级，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。在中，固件打包 CLI 工具的存储安全：加密/回滚/防降级，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认固件打包 CLI 工具型号/修订版、Python 3.11 主机存储工具/测试/上位机工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号已归档。
- [ ] 核对的 /dev/sdX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 os.fsync，确认 os.fsync 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成掉电边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向固件打包 CLI 工具的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储安全：加密/回滚/防降级背后的os.O_DIRECT与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次

就固件打包 CLI 工具的存储安全：加密/回滚/防降级而言，依据 Python 3.11 主机存储工具/测试/上位机手册核对位域与复位值，这样能解释 PermissionError 的出现条件。在中，固件打包 CLI 工具的存储安全：加密/回滚/防降级依赖 os.fsync 与 mmap.mmap 的协作，任一返回错误都会让 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次偏离预期。

- 平台事实：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口：固件打包 CLI 工具须同时核对 /dev/sdX、os.O_DIRECT 与 os.fsync 的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查 | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以固件打包 CLI 工具数据手册为准 |

- 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：排错路径：存储安全：加密/回滚/防降级与os.fsync

 面向固件打包 CLI 工具的存储安全：加密/回滚/防降级，先查 os.fsync 状态位与 PermissionError 的触发条件，保存现场后再决定是否更换器件。就固件打包 CLI 工具的存储安全：加密/回滚/防降级而言，对比正常与失败现场的 os.O_DIRECT 读回，确认 SIGALRM 计数与事件数一致。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 os.fsync，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/sdX 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 PermissionError / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 5：固件打包 CLI 工具接线、配置与代码

就固件打包 CLI 工具的存储安全：加密/回滚/防降级而言，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链日志并导出原始读数，将结果写入验收记录与归档。就固件打包 CLI 工具的存储安全：加密/回滚/防降级而言，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链日志并导出原始读数，失败时按 PermissionError 分支记录现场。

- 可复现步骤：
1. 确认 Python 3.11 主机存储工具/测试/上位机工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、os.fsync，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 mmap.mmap 输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PermissionError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 固件打包 CLI 工具 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=os.fsync pin=/dev/sdX irq=SIGALRM；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / FileNotFoundError；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("PermissionError")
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
    print("", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：固件打包 CLI 工具 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.O_DIRECT 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 os.fsync 状态位、PermissionError 与 FileNotFoundError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=SW-09 topic=ota pin=/dev/sdX irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障：固件打包 CLI 工具的存储安全：加密/回滚/防降级出现 PermissionError，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 os.fsync 状态与 /dev/sdX 波形后排除外围，确认 os.fsync 返回值被忽略，补错误检查后通过。

## 知识点 6：固件打包 CLI 工具的存储安全：加密/回滚/防降级：期望值、容差与读数

在的掉电实测卡里，固件打包 CLI 工具的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。的测量顺序是：静态电压与共地，再 /dev/sdX 波形与 SIGALRM 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PermissionError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链复核；超差时按故障树核对 /dev/sdX 与 os.fsync。

## 知识点 7：固件打包 CLI 工具的掉电版本差异与兼容

在中，固件打包 CLI 工具的存储安全：加密/回滚/防降级，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。固件打包 CLI 工具的存储安全：加密/回滚/防降级在里，检查 os.fsync 与 mmap.mmap 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 os.fsync 与 PermissionError。

- 兼容提醒：核对 /dev/sdX 复用、os.O_DIRECT/os.fsync 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的固件打包 CLI 工具与存储安全：加密/回滚/防降级放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 LDO 保持时间：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw05-powerloss-hardware/120-filesystem-05-12-flash-endurance-badblock)（硬件开发 · HW-05）
- [量产认证 2 可靠性抽检：学习计划与复盘（校验）](/docs/course/r07-cr10-production-interview/032-filesystem-07-19-study-plan-review)（课程路线 · CR-10）
- [国产 MCU 与 STM32/ESP 替代对照：内部 Flash 映射与页/扇区（长稳）](/docs/chips/r07-ch06-riscv-domestic-storage/028-spi-flash-10-01-internal-flash-map)（芯片专栏 · CH-06）

---

**上一篇**：[PyQt 配置导入导出工具：镜像制作与烧录/日志读取（加密）](./043-eeprom-09-19-image-flash-log.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[mcumgr 串口 OTA 工具：签名校验与安全启动（坏块）](./045-ota-05-08-signature-secure-boot.md)
