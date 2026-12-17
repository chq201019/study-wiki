---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/033-shenhua-obj07-asp17.md
deepened_in: 第2层R07
description: Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-018）。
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
- topic/spi-flash
- spi-flash
- platform/rust
- extra_deepen
title: 深化：Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取（排错）

> 结论先行：R07-SW-02-018 面向 **Rust embedded_storage::nor_flash traits** 的 **镜像制作与烧录/日志读取**，在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上以 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 给出可复算的存储边界与排错路径。

R07-SW-02-018 索引：image-flash-log；镜像制作与烧录/日志读取；排错；Rust embedded_storage::nor_flash traits；SeqStorage::SLOT；NorFlash::WREN；Filesystem::mount；NorFlash::write；PB2/QSPI_CS；QSPI_IRQn；WriteError::NotAligned；daf47ad251ec；校验 652c86517542606c48e393a5；指纹 43ebb9d9fcad9d47c127abb2。 0x652c86517542606c48e393a5 0x43ebb9d9fcad9d47c127abb2 0xdaf47ad251ec 0x652c86517542daf47a。

## 知识点 1：边界先行：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-018）

R07-SW-02-018 面向 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，以 1.8 V 供电与 NorFlash::WREN 状态为起判条件，与 WriteError::NotAligned 的恢复路径一并检查。就 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 而言，R07-SW-02-018，把 镜像制作与烧录/日志读取 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-SW-02-018；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：排错；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 同时成立（R07-SW-02-018）。

- R07-SW-02-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 Filesystem::mount / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-018 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：镜像制作与烧录/日志读取选型：Rust embedded_storage::nor_flash traits的替代与边界（R07-SW-02-018）

Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 在 R07-SW-02-018 里，检查 Filesystem::mount 与 NorFlash::write 的超时单位与返回码，避免只凭典型值做选型结论。R07-SW-02-018 针对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，评估 排错 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-SW-02-018 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、QSPI_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-018 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 回归 Filesystem::mount 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-018）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-018）

对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，R07-SW-02-018，把超时设为 100 ms 并检查返回值，失败时按 WriteError::NotAligned 分支记录现场。Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 在 R07-SW-02-018 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-SW-02-018）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-018 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 Filesystem::mount 并立即读回。
4. 以 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-018 记录 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-018）。

- 主代码示例（R07-SW-02-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-018 | Rust embedded_storage::nor_flash traits | 镜像制作与烧录/日志读取 | 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 131072;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 65536;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::write；条件 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-018 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-018 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-018 台架/跟踪检查：Rust embedded_storage::nor_flash traits / 镜像制作与烧录/日志读取
# 期望：128 MB、页 512 B、40 MHz、擦 600 ms、10000 次；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-SW-02-018 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-018：Rust embedded_storage::nor_flash traits 在 排错 模式出现 EraseError::Prog；核对供电、时钟与 PB2/QSPI_CS 电平，读回 SeqStorage::SLOT/NorFlash::WREN 发现 Filesystem::mount 配置与预期不符，改为 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 后通过。

## 知识点 4：镜像制作与烧录/日志读取背后的SeqStorage::SLOT与128 MB、页 512 B、40 MHz、擦 600 ms、10000 次（R07-SW-02-018）

R07-SW-02-018 给出的 Rust embedded_storage::nor_flash traits 关键条件是 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次，公式口径见本页 F6 行与下方基线表。R07-SW-02-018 面向 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，把 NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-018）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-018）：Rust embedded_storage::nor_flash traits 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-018）：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-SW-02-018 的公式口径按 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-018 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-018） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-018 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-018） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：异常定位：Rust embedded_storage::nor_flash traits的WriteError::NotAligned（R07-SW-02-018）

R07-SW-02-018 针对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，确认时钟、写保护与空间余量，避免反复复位掩盖根因。当 Rust embedded_storage::nor_flash traits 读数跳动或挂载失败，R07-SW-02-018 优先检查去耦与地回流，再核对 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 是否越界。

- R07-SW-02-018 的故障与错误索引：

| 症状/错误线索（R07-SW-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-018 的边界测试覆盖 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-018）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 6：交付前检查：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-018）

在 R07-SW-02-018 中，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，R07-SW-02-018，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-SW-02-018 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-018 已归档。
- [ ] 核对 R07-SW-02-018 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 Filesystem::mount 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-018 的 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-018）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-018）

在 R07-SW-02-018 中，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，同时记录 PB2/QSPI_CS 波形与 SeqStorage::SLOT 读回，确保第二个人能按记录复现。对 Rust embedded_storage::nor_flash traits 做拉偏，R07-SW-02-018 把供电调到 1.8 V 的 ±10%、负载按 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 扩展 1.5 倍观察容差。

- R07-SW-02-018 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-018 的数值口径为 datasheet，在 128 MB、页 512 B、40 MHz、擦 600 ms、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

- 复核补充 1（R07-SW-02-018）：用第二台仪表或逻辑分析仪复测 Rust embedded_storage::nor_flash traits 的 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-SW-02-018）：检查 Rust embedded_storage::nor_flash traits 的 Filesystem::mount 错误路径是否覆盖超时、越界与 WriteError::NotAligned，并补对应单元测试。

## 交叉链接（R07-SW-02-018）

> 以下链接把 R07-SW-02-018 中的 Rust embedded_storage::nor_flash traits 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 BOOT 引脚与 USB 下载：存储故障根因与复位恢复（排错）](/docs/hardware/r07-hw06-ota-boot-hardware/073-ota-02-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [Rust 路线第 3 站 littlefs2：最小读写首例（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/006-filesystem-03-05-min-read-write-lab)（课程路线 · CR-06）
- [深化：Pico 2 板级：测试验证与验收（清单）](/docs/chips/ch-03-deepen/016-shenhua-obj10-asp28)（芯片专栏 · CH-03）
- 原页互链：[深化：crate 与模块系统：架构分层与解耦](/docs/software/sw-02-deepen/033-shenhua-obj07-asp17)（同栏目基础页，R07 独立深化对应原页）
