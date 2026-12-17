# -*- coding: utf-8 -*-
"""第 2 层 R05 分支 B：完整 Rust 教程章节元数据（在 R04 基线上前置 R05 新事实、追加 R05 新坑点与来源）。

R05 主线：C09 智能指针整章、C10 错误处理整章、C11–C24 支撑页（无线/网络/协议与工程化新角度）、
五类专题 390 节；每章新增 12 条可核验事实（前置到 facts 列表）与 4 条坑点，来源补 2026-12-16 核验日期。
"""
import copy
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rust_r04_chapters as R4

VERIFY = '（核验日期 2026-12-16）'
R05_STD = 'Rust 1.85.0 标准库文档：std::sync、std::cell、std::error、std::net（doc.rust-lang.org/1.85.0/std/，核验日期 2026-12-16）'
R05_BOOK = 'The Rust Programming Language：Smart Pointers、Error Handling 与 Fearless Concurrency（doc.rust-lang.org/book/，核验日期 2026-12-16）'
R05_CARGO = 'The Cargo Book：Workspaces、Features、Profiles 与 Build Scripts（doc.rust-lang.org/cargo/，核验日期 2026-12-16）'
R05_EMB = 'The Embedded Rust Book 与 embedded-hal 1.0 文档（docs.rust-embedded.org/book/、docs.rs/embedded-hal/1.0.0/，核验日期 2026-12-16）'
R05_EMBASSY = 'Embassy 官方文档：embassy-executor、embassy-time、embassy-sync 与 embassy-stm32（docs.embassy.dev/，核验日期 2026-12-16）'
R05_PROBE = 'probe-rs 文档：命令行、目标配置与 RTT（probe.rs/docs/，核验日期 2026-12-16）'
R05_TOKIO = 'Tokio 官方文档：select、timeout、sync 与 task（docs.rs/tokio/latest/tokio/，核验日期 2026-12-16）'
R05_SERDE = 'Serde 文档：derive 属性、rename、alias 与 deny_unknown_fields（serde.rs/，核验日期 2026-12-16）'

R05_FACTS = {
    'C09': [
        'Box<T> 在堆上分配并把 T 的地址固定在堆块中，递归枚举变体写成 Box<Node> 后类型尺寸在编译期可确定为指针宽度。',
        'Box 实现了 Deref 与 DerefMut，方法调用会自动解引用到内部值，但 Deref 强制转换只发生在引用传递与方法查找位置。',
        'Box 离开作用域时按值析构内部 T，Drop::drop 接收 &mut self，提前释放可用 std::mem::drop 或 Option::take。',
        'Rc<T> 使用非原子计数，clone 只增加计数而不克隆数据，strong_count 与 weak_count 返回当前共享与弱引用数量。',
        'Rc<T> 不实现 Send 与 Sync，把 Rc 跨越线程边界会触发 E0277，需要改成 Arc 或在线程内重新构造共享数据。',
        'Arc<T> 通过原子操作维护引用计数，clone 与 drop 带原子开销，单线程场景没有共享线程需求时优先 Rc 或直接借用。',
        'Arc<Mutex<T>> 在 lock 后得到 MutexGuard，守卫未释放前其他线程阻塞，守卫跨 await 持有会因非 Send 而编译失败。',
        'Weak<T> 由 Rc::downgrade 或 Arc::downgrade 创建，upgrade 返回 Option<Rc<T>>，强计数归零后返回 None，适合父节点反向引用。',
        'RefCell<T> 把借用检查移到运行期，borrow 与 borrow_mut 通过 Ref/RefMut 守卫记录借用标志，冲突时直接 panic。',
        'RefCell::try_borrow 与 try_borrow_mut 返回 Result，可在运行时冲突时返回 Err 而不是 panic，适合可恢复的共享状态访问。',
        'Cell<T> 不返回内部引用，通过 get、set、replace、take 整体复制或交换值，适用于 Copy 标志位与计数器。',
        'Cow<str> 在只读时保持 Borrowed 借用，调用 to_mut 或 into_owned 才克隆为 Owned，适合配置覆盖与延迟规范化。',
    ],
    'C10': [
        '问号运算符对 Result 调用 From::from 转换错误类型后提前返回，要求当前函数返回类型与 Ok 类型一致且错误可转换。',
        'std::error::Error 要求实现 Display 与 Debug，source 默认返回 None，覆写 source 可用 Some(&err) 暴露底层根因。',
        'Box<dyn Error> 依赖 \'static 与 Debug 约束，可把不同错误统一装箱，但在库公开 API 中通常保留具体错误枚举。',
        'Result::map_err 只改错误分支，and_then 串联可失败步骤，or_else 接收错误并返回新的 Result 用于恢复，inspect_err 仅观察错误。',
        'unwrap 与 expect 在 Err 时 panic，适合测试与不可恢复的初始化不变量，库函数与请求热路径应返回可分类错误。',
        'catch_unwind 只在 panic=unwind 时捕获展开，闭包需满足 UnwindSafe，捕获后不能假设共享状态仍然一致。',
        'main 返回 Result<(), E> 时 E 需实现 Debug，返回 Err 会打印 Debug 信息并以非零退出码结束进程。',
        'From<io::Error> 转换时应保留 ErrorKind 或 error source，把可重试的 WouldBlock、TimedOut 与不可恢复错误区分开。',
        '错误枚举实现 From 后问号运算符可直接向上传播，为每个来源错误自定义变体比统一字符串更能保留可测试的分类信息。',
        '错误上下文包装可在每层用 map_err 添加操作名与输入摘要，打印时沿 source 链逐层输出根因与位置。',
        'panic=abort 在嵌入式与 release 配置中常见，会直接陷入陷阱或复位，不执行栈展开与析构，因此错误应优先用 Result 表达。',
        '重试策略需要幂等前提与上限，指数退避加入抖动避免同时重连风暴，最终失败要保留最后一次错误作为根因。',
    ],
    'C11': [
        'Cargo workspace 根 Cargo.toml 用 [workspace] members 列出成员，所有成员共享一个 Cargo.lock 与 target 目录。',
        'workspace.dependencies 声明公共版本，成员用 dep.workspace = true 继承，可避免多 crate 依赖版本漂移。',
        'feature 在 [features] 中声明，default 可被 --no-default-features 关闭，用于裁剪无线协议栈或驱动实现。',
        'resolver = "2" 按目标平台与构建依赖分别解析特性，避免主机构建依赖把 std 特性带到 no_std 目标。',
        'pub use 可以把内部模块重导出为稳定门面路径，重构模块文件位置时外部调用者无需改动 use 路径。',
        'pub(crate) 仅当前 crate 可见，pub(super) 仅父模块可见，访问私有项会触发 E0603。',
        'lib 目标适合被测试与二进制复用，src/bin 或 [[bin]] 定义入口，cargo build --bin 只构建指定可执行文件。',
        '文档测试默认编译运行 lib 文档中标记为 rust 的代码块，cargo test --doc 可单独执行并验证示例输出。',
        'build.rs 通过 cargo:rerun-if-changed 与 cargo:rerun-if-env-changed 控制重跑，并用 env! 在编译期读取注入变量。',
        'cargo metadata --format-version 1 输出 JSON 依赖图，cargo tree -e features 可查看特性启用来源与重复版本。',
        'no_std 依赖树中若某个 crate 默认启用 std，需要 default-features = false 并选用 no_std 兼容特性才能通过交叉构建。',
        'cargo publish --dry-run 会打包并检查清单字段与路径，不实际发布到 crates.io，适合发布前本地验收。',
    ],
    'C12': [
        '#[cfg(test)] mod tests 内的单元测试可访问父模块私有项，tests/ 目录集成测试只能使用 crate 公开 API。',
        'assert_eq! 要求比较类型实现 PartialEq 与 Debug，缺少 Debug 会触发 E0277，可用自定义断言避免不必要约束。',
        'cargo test 默认并行运行测试，-- --nocapture 显示输出，-- --test-threads=1 可串行定位共享状态污染问题。',
        'cargo test --doc 执行文档示例，示例中使用问号运算符时需要把示例包装为返回 Result 的函数或隐藏初始化。',
        '属性测试通过随机输入与收缩寻找反例，协议解析器常对长度、校验和与截断输入生成策略并断言不 panic。',
        'mock 协议层或 HAL trait 可记录调用序列并注入超时与错误，在主机测试中验证重试、回退与错误分支。',
        '基准测试应固定输入规模与编译配置，std::hint::black_box 可阻止编译器消除待测计算，结果需重复采样。',
        '快照测试把输出与保存的黄金文本比较，适合固定结构化日志字段顺序、错误链文本与序列化 JSON。',
        'cargo llvm-cov --summary-only 输出覆盖率摘要，lcov 报告可用于 CI 的行覆盖与分支覆盖阈值门禁。',
        'cargo clippy --all-targets -- -D warnings 把 lint 警告提升为错误，cargo fmt --all -- --check 在流水线检查格式。',
        '测试夹具用 Drop 清理临时目录、端口与全局状态，固定端口冲突与测试并行叠加是偶发失败的常见来源。',
        '文档测试、单元测试与集成测试覆盖不同边界，修改解析器时应同时验证正常帧、截断帧与校验失败帧。',
    ],
    'C13': [
        'std::thread::spawn 要求闭包实现 Send 且捕获值满足 \'static，thread::scope 允许作用域线程借用局部变量并在离开前 join。',
        'mpsc::channel 返回多生产者单消费者通道，Sender 可克隆，Receiver 实现 Iterator 并在所有发送端释放后结束迭代。',
        'mpsc::sync_channel 带容量上限，send 在队列满时阻塞或 try_send 返回错误，用于给采集任务施加背压。',
        'Arc<Mutex<T>> 的 lock 返回 LockResult<MutexGuard<T>>，锁中毒会返回 PoisonError，可通过 into_inner 或恢复策略处理。',
        'RwLock 允许多个读者并发或一个写者独占，读多写少的路由表适合 RwLock，写频繁场景需评估写者饥饿与锁开销。',
        'AtomicUsize 的 fetch_add 与 load 接受 Ordering，统计计数常用 Relaxed，发布共享数据需要 Release 与 Acquire 配对。',
        'Send 表示值可跨线程移动所有权，Sync 表示共享引用可在多线程使用，Rc 不满足 Send，RefCell 不满足 Sync。',
        'JoinHandle::join 在线程 panic 时返回 Err，主线程可记录错误并决定重启工作线程，但不应假设共享状态未被部分修改。',
        'Condvar::wait 在等待时原子释放关联 Mutex，返回后必须重新检查条件并在循环中使用以避免虚假唤醒。',
        '死锁常因锁获取顺序不一致造成，统一全局锁顺序、缩小临界区、避免持锁调用外部回调可降低循环等待风险。',
        '跨线程共享只读配置可用 Arc 包装不可变结构，修改配置时用 Arc::make_mut 写时克隆或整份替换引用而非共享可变字段。',
        '线程闭包 move 捕获非 Copy 值后原变量不可再用，借用局部变量若未 move 会因生命周期可能超出函数而报告 E0373。',
    ],
    'C14': [
        'async fn 返回实现 Future 的匿名类型，函数体在首次 poll 前不执行，.await 展开为循环 poll 并在 Pending 时让出执行权。',
        'Future::poll 接收 Pin<&mut Self> 与 &mut Context，就绪返回 Poll::Ready，未就绪返回 Poll::Pending 并保留 Waker 供唤醒。',
        'Pin<&mut T> 阻止在 T 未实现 Unpin 时被移动，自引用 Future 依赖固定地址，pin! 宏可在栈上固定 Future。',
        'tokio::select! 等待多个分支并取消未完成分支的 Future，添加 biased 可固定轮询顺序，取消点后需检查状态是否一致。',
        'tokio::time::timeout 包裹 Future，超时返回 Elapsed 并丢弃原 Future，适合网络请求与采集超时保护。',
        'tokio::spawn 要求 Future 实现 Send 与 \'static，非 Send 任务可用 spawn_local 或在当前任务内直接 await。',
        '跨 await 持有 std::sync::MutexGuard 会让 Future 不满足 Send，改用 tokio::sync::Mutex 或缩短守卫作用域。',
        'tokio::task::spawn_blocking 把阻塞文件、CPU 或同步 IO 任务交给阻塞线程池，避免占住异步工作线程。',
        '异步通道如 tokio::sync::mpsc 带容量上限，send().await 在队列满时挂起生产者，形成异步背压。',
        'JoinHandle::await 返回 Result<T, JoinError>，任务 panic 或被取消时返回 Err，可在监督任务中记录并重启关键任务。',
        '临时值跨 await 借用可能触发 E0716，应先用 let 绑定拥有值的变量，再在其上创建借用并 await。',
        '极简执行器通过轮询 Future 并在 Pending 时保存 Waker，wake 后重新入队，阻塞调用会拖住整个单线程执行器。',
    ],
    'C15': [
        'macro_rules! 按 token 树匹配，$expr:expr、$ident:ident、$ty:ty 等片段说明符决定可接受的语法类别与跟随限制。',
        '宏展开具有卫生性，宏内部定义的局部变量不会与调用点同名变量冲突，但宏引用外部路径时需写完整路径或 use。',
        '重复语法 $(...),* 展开逗号分隔列表并允许尾随逗号，$(...)* 与 $(...)+ 分别表示零次或多次与至少一次。',
        'compile_error!("...") 可在匹配到非法输入时生成清晰编译错误，比展开成难懂的后续类型错误更易定位。',
        '过程宏分为 derive、属性宏与函数宏，必须放在 proc-macro = true 的独立 crate，输入输出为 proc_macro::TokenStream。',
        'derive 宏声明为 #[proc_macro_derive(Name, attributes(helper))]，生成 impl 时需要拆分泛型参数并保留 where 子句。',
        'syn 把 TokenStream 解析为语法树，quote! 把 Rust 片段转回 TokenStream，to_string().parse() 可返回编译错误位置。',
        'cargo expand 输出宏展开后的源码，cargo expand --lib 可用于核对生成的实现、字段顺序与重复定义冲突。',
        'cfg!(feature = "mqtt") 在编译期求值为 bool，而 #[cfg(feature = "mqtt")] 条件编译整个条目，两者用途不同。',
        '宏递归深度受 recursion_limit 限制，生成大型寄存器表或协议字段表更适合用数组、常量表或 build.rs 生成。',
        '宏生成的方法若依赖外部 trait，展开代码应写完整 trait 路径，否则调用点缺少导入时会触发 E0599。',
        '声明宏匹配规则按顺序尝试，较宽泛的 $($t:tt)* 放在前面会吞掉后续规则，应把具体模式放在前面并加测试。',
    ],
    'C16': [
        'unsafe fn 表示调用者需满足安全前提，应使用 # Safety 文档段落写明指针非空、对齐、有效与生命周期要求。',
        'std::ptr::read_volatile 与 write_volatile 保证访问真实发生，不会被优化消除，适合内存映射寄存器与硬件状态轮询。',
        'slice::from_raw_parts(ptr, len) 要求指针非空且对齐、len 不超过分配大小，切片生命周期内底层内存不能被释放或可变别用。',
        'MaybeUninit<T> 允许延迟初始化，assume_init 只能在对所有字段完成初始化后调用，读取未初始化内存属于未定义行为。',
        '#[repr(C)] 固定结构体字段顺序与 C ABI 对齐，跨 FFI 传递前用 size_of 与 offset_of 核对字段偏移与总大小。',
        'edition 2024 中 extern "C" 块必须写 unsafe extern "C"，其中声明的外部函数默认是 unsafe 调用。',
        'CStr::from_ptr 借用以 NUL 结尾的 C 字符串，to_str 校验 UTF-8；传给 C 的 CString 需保证在调用期间存活。',
        'Rust 导出给 C 的函数使用 extern "C" 与 #[unsafe(no_mangle)]，并避免 panic 跨越 ABI 边界触发未定义行为。',
        'union 字段读取需要 unsafe 且必须知道当前活跃字段，可用带判别值的枚举包装或安全构造器限制访问。',
        'transmute 不检查尺寸与有效性，能用 from_ne_bytes、指针转换或显式构造函数替代时应优先使用安全替代。',
        'C 错误码包装为 Result 时可在边界函数检查返回码并读取错误字符串，原生库错误用 NonNull 与 RAII 守卫管理释放。',
        'Miri 可检测未初始化读取、越界、悬垂引用与对齐错误，cargo miri test 适合验证 unsafe 封装的主机侧单元测试。',
    ],
    'C17': [
        '#![no_std] 禁用 std，仅使用 core 与可选 alloc，固件入口常写 #![no_main] 并由 cortex-m-rt 提供复位处理与 .data/.bss 初始化。',
        '#[panic_handler] fn(&PanicInfo) -> ! 必须且只能定义一个，panic-halt 与 panic-probe 是常用实现，重复定义会导致链接冲突。',
        'memory.x 的 MEMORY 块定义 FLASH 与 RAM 的 ORIGIN 和 LENGTH，链接脚本决定 .text、.rodata、.data 与 .bss 布局。',
        '使用 alloc 需要 #[global_allocator] 全局分配器实现与堆区域设置，Box 与 Vec 分配失败会走 allocation error 处理路径。',
        'critical_section::with 关闭相关中断执行临界区，需由 cortex-m 等实现提供 critical-section 后端，临界区应尽量短。',
        'cortex_m::Peripherals::take 只成功一次并返回 Option，用于保证外设寄存器所有权唯一，避免多处并发修改。',
        'heapless::Vec<T, N> 在栈或静态区保存固定容量数组，push 返回 Result，适合无堆固件的队列与日志缓冲。',
        'defmt 通过占位格式与 interned 字符串减少日志体积，defmt-rtt 把日志写入 RTT 缓冲，需在 Cargo.toml 启用 defmt 特性。',
        'probe-rs run --chip STM32F103C8 构建或加载 ELF、烧录并复位目标，同时附带 RTT 日志与 panic 信息。',
        'thumbv7m-none-eabi 对应 Cortex-M3，thumbv6m-none-eabi 对应 Cortex-M0，交叉编译前需 rustup target add 安装核心库。',
        '缺少 core 目标库会报 E0463，链接脚本区域溢出会在链接阶段报告 section will not fit in region。',
        'Exec format error 表示产物架构与运行主机不一致，可用 file 与 uname -m 对照 target 三元组和可执行格式。',
    ],
    'C18': [
        '#[embassy_executor::main] 生成入口并创建执行器，Spawner 用于 spawn 带 #[embassy_executor::task] 标注的异步任务。',
        'embassy_time::Timer::after(Duration::from_millis(500)).await 挂起当前任务而不阻塞执行器，其他任务可继续运行。',
        'embassy_time::Ticker 每隔固定 Duration 产生一个节拍，配合 next().await 可实现周期采样与定时上报。',
        'Embassy 任务池容量由任务宏静态分配，池满时 spawn 返回 SpawnError::Full，应限制同时存活任务数或处理错误。',
        'embassy_stm32 通过 feature 选择芯片型号与 time-driver 等外设驱动，未启用对应外设时类型与 trait 实现会缺失。',
        'embassy_sync::channel::Channel 提供异步发送与接收端，容量由 const N 决定，send().await 在满时挂起形成背压。',
        'embassy_sync::Signal 保存最近一次通知供任务等待，适合中断或高优先级任务通知低优先级任务处理事件。',
        '在 async 任务中使用阻塞延时或忙等会占住执行器，应改用 Timer::after 或拆到阻塞任务，避免其他任务饥饿。',
        'embassy_stm32 的初始化把外设拆分为类型化对象，GPIO 需要先配置输出电平再 unwrap 为 Output 才能操作引脚。',
        '异步 I2C/SPI/UART 通过 embedded-hal-async trait 调用并在事务期间让出执行器，错误由具体 HAL 类型的 Error 关联类型给出。',
        '跨任务共享状态可使用 embassy_sync::blocking_mutex::raw::CriticalSectionRawMutex 与 RefCell 或 Mutex 包装。',
        '低功耗模式下定时器精度受时钟源与唤醒延迟影响，需记录实际周期偏差与补偿策略，不能只看配置值。',
    ],
    'C19': [
        'embedded-hal 1.0 的 digital::OutputPin 提供 set_high、set_low 与 set_state，错误类型由关联类型 Error 决定。',
        'embedded-hal 1.0 的 i2c::I2c 提供 read、write、write_read 与 transaction，transaction 可在一次事务中组合写与读操作。',
        'embedded-hal 1.0 的 spi::SpiDevice::transaction 接收闭包并对其中多个 SpiBus 操作保持片选有效，适合连续寄存器读写。',
        'embedded-hal 1.0 的 delay::DelayNs 提供 delay_ns 及默认的 delay_us、delay_ms，主机 mock 可记录延时参数用于断言。',
        'embedded-hal-async::adc::OneShot 的 read 返回 Future，embedded-hal-async::pwm::SetDutyCycle 可异步设置占空比比例。',
        '驱动 crate 只依赖 embedded-hal trait 而不依赖具体芯片 HAL，同一驱动可在 STM32、nRF、RP2040 等平台复用。',
        'embedded-hal-bus 的 RefCellDevice 与 MutexDevice 可为多个设备驱动共享同一 I2C 或 SPI 总线并处理设备错误。',
        'I2C 从设备无应答通常返回 Nack 错误，驱动应把操作名与地址写入错误上下文，而不是忽略错误继续读无效数据。',
        'SPI 片选应由 SpiDevice 事务自动管理，手动拉低片选后异常路径未释放会导致后续设备总线争用。',
        'PWM 占空比以计数比例表示，应先读取 max_duty_cycle 并限幅到有效范围，避免超限被静默截断或写入无效比较值。',
        '无线模组 AT 命令驱动常用状态机区分发送命令、等待 OK、解析错误与超时重试，每步都应有可测试的转移条件。',
        'RTIC 通过任务优先级与资源管理提供静态调度，与 Embassy 的协作式异步模型不同，但可复用 embedded-hal 驱动。',
    ],
    'C20': [
        'std::net::TcpListener::bind 绑定本地地址并返回 Result，端口被占用时返回 AddrInUse，需要显式处理而不是 unwrap。',
        'TcpStream 是字节流接口，单次 read 可能短读，read_exact 需要读到填满缓冲区或遇 EOF 返回 UnexpectedEof。',
        'UdpSocket::recv_from 返回 (字节数, SocketAddr)，UDP 不保证顺序与送达，适合发现与遥测等可容忍丢包场景。',
        'HTTP 请求行由方法、目标与版本组成，解析器必须限制头部总长度与行数，防止恶意输入造成内存膨胀。',
        'serde 通过 #[derive(Serialize, Deserialize)] 生成代码，#[serde(rename)] 与 alias 可兼容字段名变化，unknown 字段可用 deny_unknown_fields 拒绝。',
        'serde_json::from_str 需要明确目标类型，from_slice 可读字节缓冲；序列化错误要包含字段路径便于定位配置问题。',
        'std::env::args 返回命令行参数迭代器，CLI 子命令应按层级解析并为错误输入输出帮助文本与非零退出码。',
        'tracing 的 info!、error! 宏记录结构化字段，#[instrument] 为函数创建 span，日志字段应包含任务名、连接标识与错误上下文。',
        'MQTT 剩余长度采用 1 到 4 字节变长编码，每字节低 7 位为数据、最高位表示是否继续，解码时要限制最大长度防止越界。',
        'MQTT 主题通配符有 + 匹配单层与 # 匹配多层，匹配器需验证订阅格式合法性并避免把 # 匹配到主题分隔符内部。',
        '子进程通过 std::process::Command 启动后必须 wait 回收退出码，否则可能留下僵尸进程，stderr 也应捕获用于错误诊断。',
        '优雅退出可在收到终止信号后停止接收新任务、刷新发送缓冲并关闭连接，超时后强制退出避免永久挂起。',
    ],
    'C21': [
        'std::panic::set_hook 安装自定义 panic 钩子，可从 PanicHookInfo 读取位置、负载与线程名并写入日志或持久存储。',
        '主机 mock HAL 通过实现 embedded-hal trait 并记录调用序列，可在不连接硬件的情况下断言引脚、I2C 与 PWM 行为。',
        'mock TCP 对端可注入延迟、短读与重置错误，验证超时、重试与退避逻辑，避免依赖真实网络造成测试不稳定。',
        'cargo size 显示 ELF 各段大小，nm -S --size-sort 按符号大小排序，定位体积异常时常看到格式化字符串与 panic 元数据。',
        'release profile 的 opt-level、lto、codegen-units 与 panic 设置影响体积与性能，比较前必须固定 profile 与目标三元组。',
        'cargo llvm-cov --summary-only 输出覆盖率摘要，基准与覆盖率应在同一工具链与同一输入规模下对比。',
        '测试并行共享全局状态或固定端口会导致偶发失败，可使用串行测试、随机分配端口或为每个测试创建独立临时目录。',
        'panic 被 catch_unwind 捕获后不应继续复用可能处于不一致状态的共享结构，记录位置并重建资源更安全。',
        '基准结果可能因编译器消除未使用计算而失真，使用 black_box 包裹输入输出并多次采样报告分布。',
        '目标板与主机测试验证不同边界，主机模型只能证明逻辑与类型约束，外设时序、内存布局与功耗仍需目标板核对。',
        'CI 缓存键应包含工具链版本、目标三元组、Cargo.lock 哈希与 feature 组合，避免复用错误架构或旧依赖产物。',
        '回归基准应设定合理阈值与噪声容忍度，阈值过严会在共享 CI 机器上频繁误报，过松则失去防退化作用。',
    ],
    'C22': [
        '串口到 MQTT 网关通常分层为串口帧解析、协议转换、发送队列与网络客户端，层间用明确数据结构与错误类型解耦。',
        '串口帧解析状态机应处理帧头、长度、负载、校验和与超时，流式输入可拆包与粘包，解析器输出完整帧或明确错误。',
        'BLE 串口帧常带长度与校验字段，解析器需要验证长度上限并按最大帧长预分配缓冲，避免恶意长度导致内存膨胀。',
        'AT 指令驱动以命令发送、等待响应、解析 OK 或 ERROR、超时重试为状态，响应行匹配应处理回显与异步 URC。',
        'MQTT 主题路由匹配器支持 + 与 # 通配符，路由表用前缀树或分层比较实现，需拒绝非法通配符位置并测试边界。',
        '离线环形队列在网络断开时缓存遥测，容量满后需定义丢弃最旧或拒绝新消息的策略，队列元素应带序号与时间戳。',
        '断线重连采用指数退避与随机抖动，避免大量设备同时重连形成风暴，重连后按订阅表恢复会话并重发未确认消息。',
        '配置热加载需先完整解析与校验新配置，再原子替换共享引用，失败时保留旧配置并记录错误原因。',
        '网关发送队列配合有界通道形成背压，生产者等待或丢弃策略要显式选择并计入统计指标，避免内存无限增长。',
        '任务 panic 后监督任务通过 JoinHandle 返回的 JoinError 记录位置并重启，重启策略应有上限与退避避免抖动循环。',
        '发后重试可能重复投递，消息带唯一序号或幂等键让接收端去重，QoS 标记与本地持久化需共同设计。',
        '项目故障注入测试应覆盖帧截断、校验错误、网络超时、磁盘只读与任务 panic，验收记录写明复现步骤与恢复结果。',
    ],
    'C23': [
        '交叉编译需要安装目标三元组的 rust-std 组件并在 Cargo 配置中指定对应链接器，缺少链接器会在链接阶段失败。',
        '静态 musl 构建可减少对目标 glibc 版本的依赖，但需核对本地 C 库依赖与 DNS 等运行时行为差异。',
        'Docker 多阶段构建先在包含工具链的阶段编译，再复制二进制到最小运行镜像，避免把源码、缓存与调试符号带入产物。',
        'release profile 可调整 opt-level、lto、codegen-units、strip 与 panic，优化体积与性能前先记录基线与目标约束。',
        'rust-toolchain.toml 固定 channel 与组件，Cargo.lock 锁定依赖版本，两者提交仓库可提升不同机器构建的一致性。',
        'CI 缓存键应包含操作系统、工具链版本、目标三元组、Cargo.lock 哈希与 feature 组合，避免跨目标复用错误缓存。',
        '构建制品应生成校验和并在部署前验证，校验失败时中止发布并保留旧版本，避免半损坏制品进入服务。',
        'cargo audit 检查依赖公告，cargo deny 可检查许可证、重复版本与禁用 crate，发布流水线应明确阻断与告警规则。',
        '主机构建产物与目标板交叉产物应分目录保存并在文件名或校验记录中标明 target，避免误把主机二进制烧录到设备。',
        '可复现构建要求固定工具链、锁定依赖、记录构建命令与环境变量，并尽量使用确定性路径与时间戳处理。',
        '回滚脚本应在部署前验证上一版本制品仍可访问且校验和有效，回滚演练记录实际切换时间与健康检查结果。',
        '发布清单自动化检查可覆盖版本号、变更日志、许可证、校验和、链接与制品大小，减少人工遗漏。',
    ],
    'C24': [
        'C 结构体迁移为 Rust 结构体时要保留字段语义与布局约束，跨 FFI 边界继续使用 repr C，纯 Rust 内部则可利用类型系统。',
        'C 错误码迁移为 Result 枚举可把错误分类交给类型系统，边界处将错误码映射为枚举并保留原始码与上下文。',
        'C 手动 malloc 与 free 迁移为 Box 与 Vec 后由所有权与 Drop 自动释放，转移所有权前要明确释放责任属于哪一侧。',
        'C 函数指针回调迁移为 trait 对象或泛型参数，闭包捕获状态时需说明生命周期与线程约束，避免悬垂引用。',
        'C++ 类继承层级迁移为 trait 组合与枚举常能减少虚表与对象切片问题，组合优先于深层继承。',
        'C++ shared_ptr 与 unique_ptr 分别对应 Arc 与 Box 的常见语义，但 Rust 的 Rc/Arc 需要显式内部可变性才能修改共享数据。',
        'C++ 异常路径迁移为 Result 传播后错误在类型签名中可见，需检查原 catch 边界与资源清理逻辑是否仍完整。',
        'C 全局配置迁移为 OnceLock 或显式传参可减少隐式共享状态，初始化失败时返回 Result 而不是保留半初始化全局量。',
        '跨语言协议解析模块可用相同测试向量对齐结果，迁移前后逐帧比较长度、字段、校验和与错误分支输出。',
        '迁移后性能与二进制体积应与旧实现同条件对比，注意优化配置、日志级别、分配器与错误路径差异。',
        '迁移风险清单应覆盖 unsafe 面积、FFI 布局、线程模型、panic 边界、构建工具链与回滚方案，并逐项安排评审。',
        '所有权拆分可能让接口参数变多，可通过借用视图结构体与生命周期参数聚合字段，但要控制生命周期复杂度与可读性。',
    ],
    'X-01': [
        '综合实验以可运行主机模型为主线，每个实验需保留最小输入、预期输出与失败路径三条可复验证据。',
        '智能指针实验应观察引用计数与借用守卫变化，输出 strong_count、weak_count 或借用状态以证明所有权关系。',
        '错误处理实验应区分错误类型、错误分类与恢复动作，用断言验证错误链与退出码而不是只打印字符串。',
        '网络协议实验在 localhost 或内存帧上进行，需固定端口或使用临时端口，避免并行测试相互争用。',
        '协议帧解析实验要覆盖正常帧、截断帧、校验失败帧与长度越界帧，解析结果与错误分支都要有断言。',
        'Cargo 与工具链实验应记录命令、版本与输出摘要，验证 feature 组合与构建目标对产物行为的影响。',
        '每个实验的主机程序不依赖外部 crate 时可独立 rustc 编译，涉及 tokio 或 serde 的说明应标注依赖前提。',
        '实验记录应写明运行边界：主机模型证明逻辑与类型约束，真实外设时序与网络环境仍需目标环境复核。',
    ],
    'X-02': [
        '错误图鉴案例应包含最小失败复现、完整错误码、触发行号与修复后回归验证四部分。',
        '所有权与智能指针错误常由移动、借用重叠或运行时借用冲突引起，修复时应优先调整作用域或所有权而非盲目 clone。',
        '错误链案例要区分根因错误与上下文错误，打印 source 链并断言最终错误分类。',
        '并发与异步错误需同时说明线程或任务边界，Send、Sync 与跨 await 借用约束往往由类型签名暴露。',
        '网络协议错误应保留输入摘要与字节偏移，长度越界与校验失败要拒绝继续解析以避免状态污染。',
        '嵌入式链接错误需对照 memory.x 区域尺寸、入口符号与 panic_handler 定义，主机侧可先通过 cargo check 排除语法错误。',
        '修复案例不能引入未说明的 unsafe 或吞掉错误的 unwrap_or_default，验收要包含原失败输入的回归测试。',
        '错误图鉴中的错误码应经 rustc --explain 核验有效，并注明 edition 2024 与 rustc 1.85 口径。',
    ],
    'X-03': [
        'API 深挖页应给出方法签名、返回类型、关键约束与最小调用示例，区分稳定版接口与需要 feature 的接口。',
        'Box、Rc、Arc 与 Weak 的转换接口成对出现，写出升级、降级、重建所有权与计数观察的对应关系。',
        'RefCell 与 Cell 的接口对比重点在是否返回引用、失败是 panic 还是 Result 以及借用守卫的生命周期。',
        '错误处理接口要说明 map 系列、问号转换、source 链与 downcast 的适用层级，避免在库接口暴露应用层上下文类型。',
        'embedded-hal 接口说明应附 trait 方法签名与关联错误类型，明确目标工程需要具体 HAL 实现而主机只做模型验证。',
        '网络接口深挖要区分阻塞与异步、短读与 EOF、超时与连接关闭，示例程序应展示边界返回值的处理。',
        'Cargo 与 rustup 命令接口应列出常用参数与输出含义，涉及发布的命令先在本地 dry-run 或只读模式验证。',
        'API 页面中的版本号、命令参数与来源链接以核验日期 2026-12-16 的文档口径为准，升级前重新核对变更日志。',
    ],
    'X-04': [
        '习题讲解页应包含题目、思路、参考答案、评分要点与常见错解，编程题还需给出可复跑的验收命令。',
        '概念题答案要能区分语言规则、标准库行为与工程选择，并举出适用与不适用场景。',
        '找错题应先定位错误码与触发行，再给出最小修复与回归测试，避免只贴修复后代码不讲原因。',
        '编程题评分关注输入边界、错误分类、所有权设计、测试覆盖与输出确定性，至少包含正常、边界与失败三类用例。',
        '智能指针习题重点检查是否存在不必要的 Rc 或 RefCell、循环引用是否被打破以及借用守卫是否跨越冲突操作。',
        '错误处理习题重点检查错误是否可分类、是否保留根因、是否误用 unwrap 或吞掉错误分支。',
        '网络协议习题重点检查帧边界、长度上限、校验与超时处理，输入应包含截断与非法字段向量。',
        '习题参考输出应与程序实际输出逐字一致，若包含随机性或端口则改为确定性注入后再作为验收基线。',
    ],
    'X-05': [
        '版本与工具链笔记必须写明核验日期、命令输出与适用 edition，版本号引用以官方文档或本机 rustc 输出为准。',
        '工具链升级前应核对 rust-toolchain 固定版本、目标组件与依赖 MSRV，升级后重新运行测试与示例编译。',
        'Cargo 配置笔记应区分仓库内配置与用户目录配置，镜像源与私有源配置不得包含令牌或内部凭据。',
        'feature 版本核验要说明默认特性、关闭默认特性与目标平台差异，避免把主机通过的组合误当成 no_std 目标通过。',
        '嵌入式 crate 版本核验应同时记录 embedded-hal、embassy、cortex-m、defmt 与 probe-rs 的兼容关系。',
        'probe-rs 命令核验需记录芯片型号、目标配置与探针信息，烧录前确认产物来自正确目标三元组。',
        'CI 与发布工具链笔记应记录缓存键、构建目标、制品校验和与回滚验证步骤，便于异地复现。',
        '工具链笔记中的易变信息若与最新官方文档不一致，应标注复查日期并逐条更新正文而非只在页尾追加说明。',
    ],
}

R05_PITFALLS = {
    'C09': [
        '把 Rc 用在需要跨线程共享的状态上，直到编译报 E0277 才改 Arc，忽略 Arc 也需要内部同步类型才能修改数据。',
        '在 RefCell 的 borrow 守卫仍存活时调用 borrow_mut，运行时 panic 且没有 try_borrow 的可恢复错误路径。',
        '用 Rc 双向强引用构造父子关系导致引用计数永不归零，排查泄漏时只检查业务逻辑不检查循环引用。',
        '为共享只读配置包 Arc 后仍处处 clone 大结构，或者为单线程树结构套 Arc 却承担原子计数成本。',
    ],
    'C10': [
        '在库公开 API 中返回 Box dyn Error 或 anyhow 风格错误，让调用方无法按错误分类做匹配与重试。',
        '用 unwrap 处理网络、IO 与配置输入这类可失败操作，导致单次异常直接终止服务且丢失上下文。',
        '实现 From 转换时丢弃原始错误或 source 链，只留下笼统字符串，日志无法定位根因与出错层级。',
        '在 panic=abort 的固件目标依赖 catch_unwind 恢复错误，或捕获 panic 后继续使用可能已损坏的共享状态。',
    ],
    'C11': [
        '工作区成员各自声明不同版本依赖且未使用 workspace.dependencies，导致特性合并冲突与重复编译。',
        '只测试默认 feature 组合，未验证 no-default-features 与目标平台组合，发布后才发现关闭默认特性无法编译。',
        '模块重构时直接移动 pub 项而不用 pub use 保留门面路径，下游代码出现 E0432 与路径破坏。',
        '把构建脚本的生成文件提交仓库或未声明 rerun-if-changed，导致本地与 CI 构建结果不一致。',
    ],
    'C12': [
        '测试依赖固定端口或共享临时文件，在并行执行时偶发失败，却通过重跑掩盖真实竞态。',
        '只写成功路径断言，未覆盖截断帧、校验失败与超时错误，解析器修复后仍可能在异常输入上 panic。',
        '属性测试或随机测试不固定种子也不打印收缩后反例，失败后无法复现与回归。',
        '用 clippy 忽略项掩盖有意义的警告，或基准测试未固定 profile 与 black_box 导致结果不可比。',
    ],
    'C13': [
        '按不同顺序获取多把锁形成循环等待，代码审查只看单函数时难以发现跨函数死锁。',
        '在持有 Mutex 守卫时调用可能阻塞或回调的代码，扩大临界区并增加锁等待与中毒风险。',
        '用 Arc 包装内部可变数据却漏掉同步，或者误以为 Rc 与 RefCell 可以直接送入线程共享。',
        '认为统计计数用 Relaxed 就足够发布共享数据，缺少 Release 与 Acquire 配对导致可见性假设错误。',
    ],
    'C14': [
        '在 async 任务里调用阻塞 IO、睡眠或忙等，占住执行器工作线程导致其他任务饥饿与超时。',
        '跨 await 持有 std::sync::MutexGuard，触发 Future 非 Send 错误后盲目改用裸锁而非调整守卫作用域。',
        'select 取消分支后未清理半完成状态，重试时出现重复发送或缓冲区残留。',
        'spawn 的任务未保存 JoinHandle 也不处理 JoinError，任务 panic 或退出后无人发现与重启。',
    ],
    'C15': [
        '宏规则把宽泛匹配写在具体匹配之前，后续规则永远无法命中且测试只覆盖正常输入。',
        '展开代码引用调用点作用域的未导入类型或方法，编译错误指向宏调用处而难以看出生成代码问题。',
        '过程宏生成泛型 impl 时直接丢弃 where 子句或泛型参数，遇到带约束类型立即编译失败。',
        '用递归声明宏生成大量字段导致达到 recursion_limit 或编译缓慢，未考虑常量表与构建脚本替代。',
    ],
    'C16': [
        '只给 unsafe 函数写注释而不写 # Safety 契约，调用方不知道指针有效范围与生命周期前提。',
        '构造 slice::from_raw_parts 时长度或对齐错误，或让切片逃逸到底层内存释放之后造成悬垂引用。',
        'FFI 结构体未加 repr C 就跨语言传递，字段偏移与枚举表示依赖编译器默认布局导致数据错位。',
        '让 panic 跨 extern C 边界展开，或释放 C 侧仍持有的 Rust 字符串指针，造成未定义行为。',
    ],
    'C17': [
        '链接脚本 FLASH 或 RAM 长度与芯片手册不一致，直到链接阶段才报区域溢出或烧录后启动失败。',
        '同时定义多个 panic_handler 或漏掉目标启动符号，链接错误信息很长却常被只看最后一行忽略。',
        '在无堆固件中直接引入依赖 alloc 的 crate 却未提供全局分配器，或者未评估静态缓冲占用。',
        '把目标三元组与产物架构弄混，在主机上运行目标 ELF 产生 Exec format error 或被误当作固件烧录。',
    ],
    'C18': [
        '在 Embassy 任务中使用普通循环忙等或阻塞延时，导致同一执行器上的其他任务长期得不到调度。',
        '任务池容量估算不足，运行时 spawn 返回 Full 却被忽略，新任务静默未启动。',
        '未启用芯片与 time-driver 对应 feature，编译报 trait 未实现却误以为是代码逻辑错误。',
        '低功耗设计只配置休眠定时器而不核对唤醒延迟与时钟源精度，实测周期偏差未做补偿。',
    ],
    'C19': [
        '驱动直接依赖具体芯片 HAL 类型而不依赖 embedded-hal trait，换平台时代码无法复用。',
        '忽略 I2C Nack、SPI 片选异常与 PWM 越界错误，总线状态卡死后没有恢复路径。',
        '多个驱动共享同一总线时未使用总线适配器或互斥包装，事务交错导致寄存器读写错乱。',
        '在驱动或异步任务里插入阻塞延时，隐藏了真实总线超时处理并破坏上层调度。',
    ],
    'C20': [
        '把 TCP 字节流当作按报文边界到达，单次 read 未处理短读与半包，粘包时解析错位。',
        '未设置连接与读取超时，远端无响应导致任务永久阻塞且无法响应退出信号。',
        'HTTP 或 MQTT 解析未限制头部与剩余长度，恶意长度字段触发巨量预分配或整数溢出。',
        '子进程未 wait 回收或忽略退出码，日志与错误处理无法区分成功与失败路径。',
    ],
    'C21': [
        '只在主机 mock 上验证通过就宣称目标板时序正确，混淆逻辑测试与硬件验证边界。',
        '测试共享固定端口或全局状态且依赖执行顺序，在并行与 CI 环境中出现无法复现的偶发失败。',
        '基准未使用 black_box 或未固定 profile，编译器优化掉待测代码后得出错误性能结论。',
        '只看 ELF 总大小不做符号排序，忽略格式化与 panic 元数据等体积热点而优化错方向。',
    ],
    'C22': [
        '网关把串口解析、协议转换与网络客户端写在同一循环中，任一层阻塞都会拖住整条链路。',
        '离线缓存与发送队列没有容量上限或丢弃策略，断网时间一长内存持续增长。',
        '重连不设退避与抖动，服务端恢复瞬间被大量网关同时重连压垮。',
        '配置热加载在解析完成前覆盖共享配置，失败后旧配置也被破坏，未做原子替换。',
    ],
    'C23': [
        '交叉编译只安装目标 rust-std 却未配置链接器，构建在链接阶段失败且错误难以定位。',
        '镜像把完整工具链、源码与调试符号带入生产，制品体积大且扩大攻击面。',
        'CI 缓存键不包含目标三元组与 Cargo.lock，复用旧架构或旧依赖产物导致行为异常。',
        '发布前不校验制品校验和也不演练回滚，损坏或不兼容版本无法快速恢复。',
    ],
    'C24': [
        '把 C 指针代码机械翻译成 Rust 后到处包 unsafe，迁移没有获得所有权与类型系统的安全收益。',
        '错误码迁移为 Result 时在边界处用 unwrap_or_default 吞掉失败，旧有错误语义被悄悄改变。',
        'C++ 继承与共享可变对象直接映射成 Rc RefCell 网络，接口复杂且引入运行时借用 panic 风险。',
        '迁移后只跑新测试不对比旧测试向量与输出，协议字段与错误分类偏差直到上线才暴露。',
    ],
    'X-01': [
        '实验只保留成功输出截图，没有最小复现与失败样例，无法验证断言真的能发现回归。',
        '网络与协议实验依赖外部服务或固定端口，离线或并行时失败且难以判断是代码问题还是环境问题。',
        '将需要第三方 crate 的示例包装成主机可独立编译示例，读者复制后无法通过 rustc 编译。',
    ],
    'X-02': [
        '错误案例只贴错误码不贴最小复现与修复回归，读者无法对照自己环境的诊断差异。',
        '修复时用盲目 clone、unwrap_or_default 或未说明的 unsafe 压掉报错，没有解释规则依据。',
        '把运行时 panic 案例写成编译错误案例，混淆 RefCell 借用冲突与编译期借用检查。',
    ],
    'X-03': [
        'API 页面只列方法名不说明返回类型、错误与 feature 前提，读者照抄后遇到约束不满足。',
        '把应用层错误处理接口推荐给库公开 API，导致调用方被迫依赖上层上下文类型。',
        '命令示例包含会修改环境或发布的步骤却没有 dry-run 提示，复现时产生副作用。',
    ],
    'X-04': [
        '习题答案只给结论不讲评分要点，同伴无法判断实现是否处理边界与错误路径。',
        '找错题修复未解释错误码与触发行，只给出另一段能编译的代码，学习价值不足。',
        '编程题未规定输出格式与确定性，随机或时间字段导致参考答案无法逐字核对。',
    ],
    'X-05': [
        '版本笔记未记录核验日期与命令输出，升级后无法判断旧结论是否仍适用。',
        'Cargo 镜像或私有源配置写入真实令牌后提交仓库，造成凭据泄露风险。',
        '忽略目标 feature 与 MSRV 兼容，只验证主机默认特性就宣布工具链升级完成。',
    ],
}

CHAPTERS = {}
for key, base in R4.CHAPTERS.items():
    if key not in R05_FACTS:
        continue
    c = copy.deepcopy(base)
    if key.startswith('X-'):
        c['dir'] = 'r05-' + {
            'X-01': 'labs', 'X-02': 'errors', 'X-03': 'api', 'X-04': 'exercises', 'X-05': 'toolchain'
        }[key]
        c['name'] = {
            'X-01': '综合实验课', 'X-02': '错误图鉴', 'X-03': 'API 深挖',
            'X-04': '习题讲解', 'X-05': '版本与工具链'
        }[key]
    c['theme'] = c['theme'] + '；R05 追加智能指针、错误处理与无线/网络/协议工程实践'
    facts = list(R05_FACTS[key]) + list(c.get('facts', []))
    seen = set()
    merged = []
    for f in facts:
        if f not in seen:
            seen.add(f)
            merged.append(f)
    c['facts'] = merged
    c['pitfalls'] = list(c.get('pitfalls', [])) + list(R05_PITFALLS[key])
    src = list(c.get('sources', []))
    extra = {
        'C09': R05_STD, 'C10': R05_STD, 'C11': R05_CARGO, 'C12': R05_CARGO,
        'C13': R05_STD, 'C14': R05_TOKIO, 'C15': R05_STD, 'C16': R05_BOOK,
        'C17': R05_EMB, 'C18': R05_EMBASSY, 'C19': R05_EMB, 'C20': R05_STD,
        'C21': R05_CARGO, 'C22': R05_SERDE, 'C23': R05_CARGO, 'C24': R05_BOOK,
        'X-01': R05_BOOK, 'X-02': R05_STD, 'X-03': R05_STD, 'X-04': R05_BOOK, 'X-05': R05_CARGO,
    }[key]
    src.append(extra)
    c['sources'] = src
    CHAPTERS[key] = c
