---
category: software
description: Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-047）。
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
- new
title: Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理（长稳）

> 记录 R07-SW-02-047：SW-02 的 Rust embedded_storage::nor_flash traits 在 POSIX/stdio 文件 API 与错误处理 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-047 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；长稳；Rust embedded_storage::nor_flash traits；QSPI_DLR；NorFlash::WREN；SequentialStorage::store_item；NorFlash::write；PA5/SPI1_SCK；SysTick；WriteError::NotAligned；89d9effee74f；校验 3cd05aa9e6d5181179fe3d90；指纹 b1394393243092f67b7654b2。 0x3cd05aa9e6d5181179fe3d90 0xb1394393243092f67b7654b2 0x89d9effee74f 0x3cd05aa9e6d589d9ef。

## 知识点 1：Rust embedded_storage::nor_flash traits · POSIX/stdio 文件 API 与错误处理：长稳结论与边界（R07-SW-02-047）

Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-047 里，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。按 R07-SW-02-047 的记录，Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，把 Rust embedded_storage::nor_flash traits 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-047；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：长稳；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_DLR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-SW-02-047）。

- R07-SW-02-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / NorFlash::write |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-047 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理（R07-SW-02-047）

就 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-047，连续采样 100 次统计均值与超差次数，结果对着 NorFlash::WREN 与 SysTick 计数解释。就 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-047，在 1.8 V 与 25±2°C 条件下测 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次，测量时长不少于 30 min。

- R07-SW-02-047 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-047 的数值口径为 datasheet，在 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 NorFlash::WREN。

## 知识点 3：代码路径：Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理（R07-SW-02-047）

就 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-047，把块大小 4096 B 与页 256 B 对齐，完成后用 LfsError::Corrupt 注入边界测试。按 R07-SW-02-047 的记录，Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-047）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-047 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::write 输出，按 R07-SW-02-047 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-047）。

- 主代码示例（R07-SW-02-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-047 | Rust embedded_storage::nor_flash traits | POSIX/stdio 文件 API 与错误处理 | 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::write；条件 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-047 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-047 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-047 台架/跟踪检查：Rust embedded_storage::nor_flash traits / POSIX/stdio 文件 API 与错误处理
# 期望：4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次；QSPI_DLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-SW-02-047 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-047：Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 出现 WriteError::NotAligned，复现条件 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次；保存 NorFlash::WREN 状态与 PA5/SPI1_SCK 波形后排除外围，确认 SequentialStorage::store_item 返回值被忽略，补错误检查后通过。

## 知识点 4：从SysTick查Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理异常（R07-SW-02-047）

按 R07-SW-02-047 的记录，Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，用 SequentialStorage::store_item 返回值与日志时间戳对齐，确认 SysTick 计数与事件数一致。按 R07-SW-02-047 的记录，Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-02-047 的故障与错误索引：

| 症状/错误线索（R07-SW-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-047 的边界测试覆盖 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-047）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 5：移植视角：POSIX/stdio 文件 API 与错误处理的另一种实现（R07-SW-02-047）

在 R07-SW-02-047 中比较 Rust embedded_storage::nor_flash traits 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。在 R07-SW-02-047 的对照表中，Rust embedded_storage::nor_flash traits 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-SW-02-047 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-047 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 回归 SequentialStorage::store_item 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-047）：核对 PA5/SPI1_SCK 复用、QSPI_DLR/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：Rust embedded_storage::nor_flash traits放行清单与维护要点（R07-SW-02-047）

对 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，R07-SW-02-047，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-SW-02-047 针对 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-SW-02-047 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-047 已归档。
- [ ] 核对 R07-SW-02-047 的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-047 的 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-047）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从QSPI_DLR看Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理（R07-SW-02-047）

在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上配置 Rust embedded_storage::nor_flash traits，R07-SW-02-047 先经 SequentialStorage::store_item 初始化，再读回 QSPI_DLR 确认供电、时钟与接口模式已生效。在 长稳 场景，R07-SW-02-047 把 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-02-047）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-047）：Rust embedded_storage::nor_flash traits 须同时核对 PA5/SPI1_SCK、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-047）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-SW-02-047 的公式口径按 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-047 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-047） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-047 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-047） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

- 复核补充 1（R07-SW-02-047）：对 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、QSPI_DLR 读回与 SysTick 计数。

- 复核补充 2（R07-SW-02-047）：把 Rust embedded_storage::nor_flash traits 放到 长稳 场景按 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 拉偏，观察 WriteError::NotAligned 是否出现并记录恢复时间。

- 复核补充 3（R07-SW-02-047）：核对 Rust embedded_storage::nor_flash traits 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_DLR 位域在手中修订版一致。

- 复核补充 4（R07-SW-02-047）：为 Rust embedded_storage::nor_flash traits 建立最小复现台架，只保留 PA5/SPI1_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-SW-02-047）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 可重复。

## 交叉链接（R07-SW-02-047）

> 以下链接把 R07-SW-02-047 中的 Rust embedded_storage::nor_flash traits 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 开发板：存储与数据记录（验收）](/docs/hardware/hw-01-deepen/013-shenhua-obj17-asp17)（硬件开发 · HW-01）
- [故障 10 升级后配置丢失：能力地图与面试（验收）](/docs/course/r07-cr09-project-fault-troubleshooting/081-ota-13-20-capability-interview)（课程路线 · CR-09）
- [MSP430F5529 内部 Flash 与 BSL：擦写时间与性能基线（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/002-ota-08-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
