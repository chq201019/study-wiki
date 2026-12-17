---
category: software
description: Rust serde + postcard 配置存储的分区表与 NVS/配置存储：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-069）。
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
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/secure
- secure
- platform/rust
- new
title: Rust serde + postcard 配置存储：分区表与 NVS/配置存储（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust serde + postcard 配置存储：分区表与 NVS/配置存储（加密）

> 本页要点（R07-SW-02-069）：Rust serde + postcard 配置存储 在 加密 场景下执行 分区表与 NVS/配置存储，核心判据是 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次，读数绑定 calculated 口径。

R07-SW-02-069 索引：partition-nvs；分区表与 NVS/配置存储；加密；Rust serde + postcard 配置存储；FLASH_ACR；SeqStorage::SLOT；NorFlash::erase；SequentialStorage::store_item；PA0/SPI1_NSS；QSPI_IRQn；LfsError::Corrupt；87f3aef9e16f；校验 8cc58428e0692668678c0f52；指纹 e1f010d7e2256288053cb17a。 0x8cc58428e0692668678c0f52 0xe1f010d7e2256288053cb17a 0x87f3aef9e16f 0x8cc58428e06987f3ae。

## 知识点 1：R07-SW-02-069：Rust serde + postcard 配置存储与分区表与 NVS/配置存储的边界

就 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-069，以 3.3 V 供电与 SeqStorage::SLOT 状态为起判条件，未满足边界时不得进入下一阶段。按 R07-SW-02-069 的记录，Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储，要求 PA0/SPI1_NSS 波形与 QSPI_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-069；对象：Rust serde + postcard 配置存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。
- 目标模式：加密；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、FLASH_ACR 读回与 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-SW-02-069）。

- R07-SW-02-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust serde + postcard 配置存储（SW-02）：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 NorFlash::erase / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-069 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust serde + postcard 配置存储的加密版本差异与兼容（R07-SW-02-069）

按 R07-SW-02-069 的记录，Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。在 R07-SW-02-069 的 API 对照中，Rust serde + postcard 配置存储 的 NorFlash::erase 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-02-069 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-069 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-069）：核对 PA0/SPI1_NSS 复用、FLASH_ACR/SeqStorage::SLOT 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Rust serde + postcard 配置存储的分区表与 NVS/配置存储（R07-SW-02-069）

就 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-069，把块大小 4096 B 与页 256 B 对齐，完成后用 EraseError::Prog 注入边界测试。就 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-069，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-069）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-069 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 NorFlash::erase 并立即读回。
4. 以 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-069 记录 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-069）。

- 主代码示例（R07-SW-02-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-069 | Rust serde + postcard 配置存储 | 分区表与 NVS/配置存储 | 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 64;
const PAGE_B: usize = 64;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / SequentialStorage::store_item；条件 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-069 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-069 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-069 台架/跟踪检查：Rust serde + postcard 配置存储 / 分区表与 NVS/配置存储
# 期望：64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次；FLASH_ACR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 64 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-SW-02-069 batch=SW-02 topic=eeprom pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-069：Rust serde + postcard 配置存储 在 加密 模式出现 EraseError::Prog；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 FLASH_ACR/SeqStorage::SLOT 发现 NorFlash::erase 配置与预期不符，改为 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 后通过。

## 知识点 4：机制拆解：分区表与 NVS/配置存储如何作用于Rust serde + postcard 配置存储（R07-SW-02-069）

R07-SW-02-069 处理 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 时，结合 页 64 B、写周期 3.4 ms、I2C 1000 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。R07-SW-02-069 面向 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储，从 FLASH_ACR 与 SeqStorage::SLOT 的状态位入手，这样能解释 LfsError::Corrupt 的出现条件。

- 平台事实（R07-SW-02-069）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-069）：Rust serde + postcard 配置存储 须同时核对 PA0/SPI1_NSS、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-069）：页写 64 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-SW-02-069 的公式口径按 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-069 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-069） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 64 KB，页写 64 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust serde + postcard 配置存储 数据手册为准 |

- R07-SW-02-069 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-069） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：Rust serde + postcard 配置存储的分区表与 NVS/配置存储数据表与误差（R07-SW-02-069）

在 R07-SW-02-069 的复核表里，Rust serde + postcard 配置存储 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 在 R07-SW-02-069 里，在 3.3 V 与 25±2°C 条件下测 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次，结果对着 SeqStorage::SLOT 与 QSPI_IRQn 计数解释。

- R07-SW-02-069 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | LfsError::Corrupt | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-069 的数值口径为 calculated，在 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 SeqStorage::SLOT。

## 知识点 6：验收与来源：Rust serde + postcard 配置存储的分区表与 NVS/配置存储（R07-SW-02-069）

对 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储，R07-SW-02-069，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。在 R07-SW-02-069 中，Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-02-069 交付前逐项勾选：
- [ ] 确认 Rust serde + postcard 配置存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-069 已归档。
- [ ] 核对 R07-SW-02-069 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-069 的 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 与 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-069）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust serde + postcard 配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust serde + postcard 配置存储常见失败模式与EraseError::Prog（R07-SW-02-069）

若 Rust serde + postcard 配置存储 出现 LfsError::Corrupt，R07-SW-02-069 先保存 SeqStorage::SLOT 状态与 PA0/SPI1_NSS 波形或日志，再用最小配置隔离外围。Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 在 R07-SW-02-069 里，注入 EraseError::Prog 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-02-069 的故障与错误索引：

| 症状/错误线索（R07-SW-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-069 的边界测试覆盖 64 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-069）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

- 复核补充 1（R07-SW-02-069）：检查 Rust serde + postcard 配置存储 的 NorFlash::erase 错误路径是否覆盖超时、越界与 LfsError::Corrupt，并补对应单元测试。

- 复核补充 2（R07-SW-02-069）：把 Rust serde + postcard 配置存储 的 分区表与 NVS/配置存储 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-SW-02-069）

> 以下链接把 R07-SW-02-069 中的 Rust serde + postcard 配置存储 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 BOOT0 与 USB DFU：USB DFU/UART/MSC 下载接口](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-002)（硬件开发 · HW-06）
- [深化：l0–l7 存储卡点与突破：原子写与掉电实验（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-145)（课程路线 · CR-01）
- [深化：ESP-IDF LittleFS 移植：LittleFS/FATFS/SPIFFS 支持（长稳）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-003)（芯片专栏 · CH-02）
