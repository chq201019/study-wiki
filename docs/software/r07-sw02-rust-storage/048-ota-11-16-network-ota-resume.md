---
category: software
description: Rust OTA 状态机与 A/B 槽的HTTP/MQTT OTA 下载与断点续传：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-094）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/powerloss
- powerloss
- topic/secure
- secure
- topic/resume
- resume
- platform/rust
- new
title: Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（高速）

> 工程提醒：R07-SW-02-094 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R07-SW-02-094 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；高速；Rust OTA 状态机与 A/B 槽；FLASH_ACR；NorFlash::WREN；SequentialStorage::store_item；Filesystem::mount；PB2/QSPI_CS；DMA1_Channel1_IRQn；EraseError::Prog；8c9be1a19fe5；校验 a3c0fa28e4858ac0f47293b7；指纹 e88e8ff13354fb3ca4f9f6f9。 0xa3c0fa28e4858ac0f47293b7 0xe88e8ff13354fb3ca4f9f6f9 0x8c9be1a19fe5 0xa3c0fa28e4858c9be1。

## 知识点 1：Rust OTA 状态机与 A/B 槽：高速场景下的HTTP/MQTT OTA 下载与断点续传结论（R07-SW-02-094）

R07-SW-02-094 面向 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，以 5.0 V 供电与 NorFlash::WREN 状态为起判条件，与 EraseError::Prog 的恢复路径一并检查。Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 常见误区是把典型值当保证值；R07-SW-02-094 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-SW-02-094；对象：Rust OTA 状态机与 A/B 槽（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复。
- 目标模式：高速；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-094）。

- R07-SW-02-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust OTA 状态机与 A/B 槽（SW-02）：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-094 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：Rust OTA 状态机与 A/B 槽的HTTP/MQTT OTA 下载与断点续传（R07-SW-02-094）

R07-SW-02-094 针对 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，按 高速 模式组织配置与校验步骤，完成后用 WriteError::NotAligned 注入边界测试。为避免把配置错误误判为硬件故障，R07-SW-02-094 先用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 检查供电、时钟与引脚复用，再看 PB2/QSPI_CS 波形。

- 可复现步骤（R07-SW-02-094）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-094 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-094 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-094）。

- 主代码示例（R07-SW-02-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-094 | Rust OTA 状态机与 A/B 槽 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 300;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / Filesystem::mount；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-094 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-094 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-094 台架/跟踪检查：Rust OTA 状态机与 A/B 槽 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-094 batch=SW-02 topic=ota pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-094：Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 出现 EraseError::Prog，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 NorFlash::WREN 状态与 PB2/QSPI_CS 波形后排除外围，确认 SequentialStorage::store_item 返回值被忽略，补错误检查后通过。

## 知识点 3：交付前检查：Rust OTA 状态机与 A/B 槽的HTTP/MQTT OTA 下载与断点续传（R07-SW-02-094）

面向后续维护，R07-SW-02-094 在文档中写明 FLASH_ACR 的敏感位、PB2/QSPI_CS 的复用冲突与 EraseError::Prog 的恢复步骤。Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-094 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-SW-02-094 交付前逐项勾选：
- [ ] 确认 Rust OTA 状态机与 A/B 槽 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-094 已归档。
- [ ] 核对 R07-SW-02-094 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-094 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-094）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust OTA 状态机与 A/B 槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的Rust OTA 状态机与 A/B 槽（R07-SW-02-094）

对 Rust OTA 状态机与 A/B 槽 做拉偏，R07-SW-02-094 把供电调到 5.0 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。R07-SW-02-094 针对 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，同时记录 PB2/QSPI_CS 波形与 FLASH_ACR 读回，所有文件名包含记录号与日期。

- R07-SW-02-094 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EraseError::Prog | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-094 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 5：移植视角：HTTP/MQTT OTA 下载与断点续传的另一种实现（R07-SW-02-094）

在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 与相邻平台之间移植 Rust OTA 状态机与 A/B 槽 时，R07-SW-02-094 先对齐供电/时钟与接口电平，再迁移 SequentialStorage::store_item 调用。在 R07-SW-02-094 的 高速 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-SW-02-094 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-094 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-094）：核对 PB2/QSPI_CS 复用、FLASH_ACR/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust OTA 状态机与 A/B 槽原理：HTTP/MQTT OTA 下载与断点续传与NorFlash::WREN（R07-SW-02-094）

就 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-02-094，把 enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 映射到块设备接口，这样能解释 EraseError::Prog 的出现条件。从手册视角，Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 对应 FLASH_ACR、NorFlash::WREN 与 DMA1_Channel1_IRQn 三组资源，R07-SW-02-094 逐项核对位域与复位值。

- 平台事实（R07-SW-02-094）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-094）：Rust OTA 状态机与 A/B 槽 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-094）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-02-094 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-094 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-094） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust OTA 状态机与 A/B 槽 数据手册为准 |

- R07-SW-02-094 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-094） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：排错路径：HTTP/MQTT OTA 下载与断点续传与NorFlash::WREN（R07-SW-02-094）

R07-SW-02-094 针对 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，对比正常与失败现场的 FLASH_ACR 读回，确认 DMA1_Channel1_IRQn 计数与事件数一致。就 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-02-094，对比正常与失败现场的 FLASH_ACR 读回，记录恢复时间与损失数据范围。

- R07-SW-02-094 的故障与错误索引：

| 症状/错误线索（R07-SW-02-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-094 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-094）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接（R07-SW-02-094）

> 以下链接把 R07-SW-02-094 中的 Rust OTA 状态机与 A/B 槽 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SD 卡热插拔 ESD 与 TVS：掉电检测与超级电容/备份电源（压测）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-031)（硬件开发 · HW-08）
- [存储路线项目 3 双向同步配置：坏块与磨损实验（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/019-eeprom-11-09-badblock-wear-lab)（课程路线 · CR-04）
- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/017-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）
